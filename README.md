# 🤖 AI Interview Preparation Agent

A full-stack, AI-powered web application designed to help users practice for job interviews. The agent provides tailored questions, evaluates answers with scores and feedback, and maintains a full history of a user's practice sessions, all powered by Google's Gemini 2.5 Pro.

---

![App Demo](placeholder_for_demo.gif) 

## ✨ Key Features

This project is a complete, multi-page web application with a robust set of features, demonstrating skills in both backend and frontend development, as well as modern AI integration.

-   **User Authentication**: Secure sign-up and login system using JWT tokens and Argon2 password hashing. Each user has a private, persistent account.
-   **Dynamic Question Generation**: Generates questions based on a user's selected job role, industry, and desired question type (Technical vs. Behavioral).
-   **Resume-Based RAG (Retrieval-Augmented Generation)**: Users can upload their resume (PDF), and the application will generate interview questions specifically tailored to their unique experience and skills.
-   **Conversational Practice**: The AI can generate relevant follow-up questions based on the user's previous answer, creating a more realistic interview flow.
-   **AI-Powered Evaluation**: Get instant, detailed feedback and a score out of 10 for every answer submitted.
-   **Persistent History**: All completed interviews (question, answer, and evaluation) are saved to a cloud-hosted PostgreSQL database (Supabase) and linked to the user's account.
-   **Analytics Dashboard**: A dedicated page that fetches a user's history and visualizes their performance, including scores over time and practice focus by job role, using Plotly.
-   **Modern UI**: A clean, multi-page user interface built with Streamlit, featuring a custom theme and a logical user flow.

## 🛠️ Tech Stack

-   **Backend**: FastAPI, Python, Uvicorn
-   **Frontend**: Streamlit
-   **AI/LLM**: Google Gemini 2.5 Pro, LangChain
-   **Database**: Supabase (Cloud-hosted PostgreSQL), SQLAlchemy
-   **Authentication**: JWT Tokens, Argon2
-   **RAG Pipeline**: FAISS (for in-memory vector search), PyPDF

## 🚀 Running Locally

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/ANSHRAJCODE/ai-interview-agent-deployed.git](https://github.com/ANSHRAJCODE/ai-interview-agent-deployed.git)
    cd ai-interview-agent-deployed
    ```

2.  **Create and Activate Conda Environment**
    ```bash
    conda create --name ai_agent_env python=3.10 -y
    conda activate ai_agent_env
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set Up Environment Variables**
    Create a `.env` file in the root directory and add your keys:
    ```
    GOOGLE_API_KEY="your_gemini_api_key"
    SECRET_KEY="your_secret_key"
    DATABASE_URL="your_supabase_postgresql_connection_string"
    ```

5.  **Run the Application**
    * Start the backend server in one terminal:
        ```bash
        uvicorn main:app --reload
        ```
    * Start the frontend app in a second terminal:
        ```bash
        streamlit run Home.py
        ```