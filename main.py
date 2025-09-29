# main.py
import os
import io
from fastapi import FastAPI, Depends, HTTPException, status, File, UploadFile
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import List, Annotated
from pypdf import PdfReader

# LangChain and RAG imports
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from dotenv import load_dotenv

import models, database, auth
from database import get_db

models.Base.metadata.create_all(bind=database.engine)
load_dotenv()

app = FastAPI(title="Interview Preparation Agent API")
model = ChatGoogleGenerativeAI(model="models/gemini-2.5-pro", temperature=0.7)

# --- In-memory store for the resume vector database ---
vector_store = None

# --- Pydantic Schemas ---
class UserCreate(BaseModel):
    username: str
    password: str

class User(BaseModel):
    id: int
    username: str
    class Config: from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class RoleRequest(BaseModel):
    role: str
    field: str
    question_type: str

class EvaluationRequest(BaseModel):
    role: str
    field: str
    question: str
    answer: str

class InterviewHistory(BaseModel):
    id: int
    user_id: int
    role: str
    field: str
    question: str
    answer: str
    evaluation: str
    class Config: from_attributes = True

class FollowupRequest(BaseModel):
    question: str
    answer: str

# --- LangChain Chains ---
generation_prompt = ChatPromptTemplate.from_template("Generate one specific, {question_type} interview question for a candidate applying for a '{role}' position in the '{field}' field. Only return the question itself.")
generation_chain = generation_prompt | model | StrOutputParser()

evaluation_chain = ChatPromptTemplate.from_template("Evaluate this answer for this question:\nQuestion: {question}\nAnswer: {answer}\n\nFormat as: Score: [Score]/10\nFeedback: [Feedback]") | model | StrOutputParser()
followup_chain = ChatPromptTemplate.from_template("Based on the previous question and answer, ask one relevant follow-up question.\nPrevious Question: {question}\nAnswer: {answer}\n\nFollow-up Question:") | model | StrOutputParser()

# --- API Endpoints ---
@app.get("/")
def read_root():
    return {"status": "Interview Agent is running"}

@app.post("/users/", response_model=User)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed_password = auth.get_password_hash(user.password)
    new_user = models.User(username=user.username, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/token", response_model=Token)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    global vector_store
    try:
        pdf_stream = io.BytesIO(await file.read())
        reader = PdfReader(pdf_stream)
        raw_text = "".join(page.extract_text() for page in reader.pages)
        
        # FIX: Clean the text to remove problematic characters
        raw_text = raw_text.encode('utf-8', 'ignore').decode('utf-8')
        
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = text_splitter.split_text(raw_text)
        
        embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
        vector_store = FAISS.from_texts(chunks, embedding=embeddings)

        return {"filename": file.filename, "status": "Resume processed successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

@app.post("/generate-resume-question")
async def generate_resume_question(request: RoleRequest):
    global vector_store
    if vector_store is None:
        raise HTTPException(status_code=400, detail="No resume has been uploaded and processed yet.")

    prompt_template = """
    Based on the following context from a candidate's resume, generate one insightful {question_type} interview question for the role of '{role}'.
    The question should be directly related to the projects or skills mentioned in their resume context.
    Context:{context}
    Question:"""
    resume_prompt = ChatPromptTemplate.from_template(prompt_template)
    
    chain = load_qa_chain(model, chain_type="stuff", prompt=resume_prompt)
    docs = vector_store.similarity_search(f"Projects and skills relevant to {request.role}")
    
    question = await chain.ainvoke(
        {"input_documents": docs, "role": request.role, "question_type": request.question_type},
        return_only_outputs=True
    )
    
    return {"question": question['output_text']}

@app.post("/generate-question")
async def generate_question(request: RoleRequest):
    return {"question": await generation_chain.ainvoke({"role": request.role, "field": request.field, "question_type": request.question_type})}

@app.post("/evaluate-answer")
async def evaluate_answer(request: EvaluationRequest, current_user: User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    evaluation = await evaluation_chain.ainvoke({"question": request.question, "answer": request.answer})
    new_interview = models.Interview(role=request.role, field=request.field, question=request.question, answer=request.answer, evaluation=evaluation, user_id=current_user.id)
    db.add(new_interview)
    db.commit()
    return {"evaluation": evaluation}

@app.post("/generate-followup")
async def generate_followup(request: FollowupRequest):
    return {"followup_question": await followup_chain.ainvoke({"question": request.question, "answer": request.answer})}

@app.get("/history", response_model=List[InterviewHistory])
def get_history(current_user: User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    interviews = db.query(models.Interview).filter(models.Interview.user_id == current_user.id).order_by(models.Interview.id.desc()).all()
    return interviews