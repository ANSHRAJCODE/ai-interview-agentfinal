import streamlit as st
import requests

st.set_page_config(page_title="Start Interview", page_icon="🎙️", layout="wide")

# --- Authentication Check ---
if 'access_token' not in st.session_state:
    st.warning("You must be logged in to access this page.")
    # FIXED: Corrected the filename for the page link
    st.page_link("Home.py", label="Go to Login Page")
    st.stop()
# --- End of Check ---

st.title(f"🎙️ The Interview Room (Welcome, {st.session_state.username}!)")

API_URL = "http://127.0.0.1:8000"

HEADERS = {"Authorization": f"Bearer {st.session_state.access_token}"}
ROLES = ["AI/ML Engineer", "Data Scientist", "Software Engineer", "DSA Specialist", "Product Manager", "UX Designer", "DevOps Engineer", "Cybersecurity Analyst"]
FIELDS = ["Data Science", "Core Subjects (OS, DBMS)", "System Design", "Fintech", "Healthcare", "E-commerce", "SaaS", "Gaming", "Cloud Computing"]

# Initialize session state variables if they don't exist
if 'role' not in st.session_state: st.session_state.role = ROLES[0]
if 'field' not in st.session_state: st.session_state.field = FIELDS[0]
if 'question_type' not in st.session_state: st.session_state.question_type = "Technical"
if 'resume_processed' not in st.session_state: st.session_state.resume_processed = False

# --- Resume Upload Section ---
st.header("1. Upload Your Resume (Optional)")
with st.expander("Upload a PDF to get resume-based questions"):
    uploaded_file = st.file_uploader("Choose your resume PDF", type="pdf")
    if st.button("Process Resume"):
        if uploaded_file is not None:
            with st.spinner('Reading and processing your resume...'):
                files = {'file': (uploaded_file.name, uploaded_file, 'application/pdf')}
                try:
                    response = requests.post(f"{API_URL}/upload-resume", files=files)
                    response.raise_for_status()
                    st.success("Your resume has been processed successfully!")
                    st.session_state.resume_processed = True
                except requests.exceptions.RequestException as e:
                    st.error(f"Error processing resume: {e}")
        else:
            st.warning("Please upload a resume file first.")

st.markdown("---")

# --- Interview Setup Section ---
st.header("2. Your Interview Setup")
with st.container(border=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        st.session_state.role = st.selectbox("Select the Job Role", ROLES, index=ROLES.index(st.session_state.role))
    with col2:
        st.session_state.field = st.selectbox("Select the Industry/Field", FIELDS, index=FIELDS.index(st.session_state.field))
    with col3:
        st.session_state.question_type = st.radio("Select Question Type", ["Technical", "Behavioral"])

    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        if st.button("Generate Generic Question"):
            with st.spinner("Generating..."):
                payload = {"role": st.session_state.role, "field": st.session_state.field, "question_type": st.session_state.question_type}
                response = requests.post(f"{API_URL}/generate-question", json=payload)
                st.session_state.question = response.json().get("question")
                if "evaluation" in st.session_state: del st.session_state.evaluation

    with btn_col2:
        if st.button("Generate from Resume", disabled=not st.session_state.resume_processed):
            with st.spinner("Generating question from your resume..."):
                payload = {"role": st.session_state.role, "field": st.session_state.field, "question_type": st.session_state.question_type}
                response = requests.post(f"{API_URL}/generate-resume-question", json=payload)
                st.session_state.question = response.json().get("question")
                if "evaluation" in st.session_state: del st.session_state.evaluation

# --- Display Question & Answer Section ---
if "question" in st.session_state:
    st.markdown("---")
    st.header("3. Your Question")
    st.markdown(f"**Question Type:** `{st.session_state.question_type}`")
    st.success(st.session_state.question)
    
    st.header("4. Your Answer")
    user_answer = st.text_area("Type your answer here:", height=200, key="user_answer")

    if st.button("Submit & Evaluate Answer"):
        if user_answer:
            with st.spinner("Evaluating..."):
                st.session_state.last_answer = user_answer
                payload = {"role": st.session_state.role, "field": st.session_state.field, "question": st.session_state.question, "answer": user_answer}
                eval_response = requests.post(f"{API_URL}/evaluate-answer", json=payload, headers=HEADERS)
                st.session_state.evaluation = eval_response.json().get("evaluation")
                st.switch_page("pages/3_Result.py")
        else:
            st.warning("Please provide an answer.")