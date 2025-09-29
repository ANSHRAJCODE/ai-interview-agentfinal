# # pages/3_📊_Result.py
# import streamlit as st
# import requests

# st.set_page_config(page_title="Your Result", page_icon="📊", layout="wide")

# if 'access_token' not in st.session_state:
#     st.warning("You must be logged in to access this page.")
#     st.page_link("1_Home.py", label="Go to Login Page")
#     st.stop()

# API_URL = "http://127.0.0.1:8000"
# st.title("📊 Your Evaluation Result")

# if "evaluation" in st.session_state:
#     st.info(st.session_state.evaluation)
#     st.markdown("---")

#     # --- NEW: Follow-up Question Feature ---
#     st.header("Continue the Conversation")
#     if st.button("Ask a Follow-up Question"):
#         with st.spinner("Generating follow-up..."):
#             payload = {"question": st.session_state.question, "answer": st.session_state.user_answer}
#             response = requests.post(f"{API_URL}/generate-followup", json=payload)
#             # Replace the old question with the new follow-up
#             st.session_state.question = response.json().get("followup_question")
#             # Clear old data and switch back to the interview page
#             st.session_state.user_answer = ""
#             del st.session_state.evaluation
#             st.switch_page("pages/2_Interview.py")
    
#     st.markdown("---")
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("Practice a New Question"):
#             st.switch_page("pages/2_Interview.py")
#     with col2:
#         if st.button("View Full Interview History"):
#             st.switch_page("pages/4_History.py")
# else:
#     st.warning("No evaluation found. Please complete an interview first.")
#     if st.button("Go to Interview Page"):
#         st.switch_page("pages/2_Interview.py")

        # pages/3_📊_Result.py
# import streamlit as st
# import requests

# st.set_page_config(page_title="Your Result", page_icon="📊", layout="wide")

# if 'access_token' not in st.session_state:
#     st.warning("You must be logged in to access this page.")
#     st.page_link("Home.py", label="Go to Login Page")
#     st.stop()

# API_URL = "http://127.0.0.1:8000"
# # API_URL = "http://interview-agent-backend:8000"
# st.title("📊 Your Evaluation Result")

# if "evaluation" in st.session_state:
#     st.info(st.session_state.evaluation)
#     st.markdown("---")

#     st.header("Continue the Conversation")
#     if st.button("Ask a Follow-up Question"):
#         with st.spinner("Generating follow-up..."):
#             # --- FIX: Use the new 'last_answer' variable ---
#             payload = {"question": st.session_state.question, "answer": st.session_state.last_answer}
            
#             response = requests.post(f"{API_URL}/generate-followup", json=payload)
#             st.session_state.question = response.json().get("followup_question")
#             del st.session_state.evaluation
#             st.switch_page("pages/2_Interview.py")
    
#     st.markdown("---")
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("Practice a New Question"):
#             st.switch_page("pages/2_Interview.py")
#     with col2:
#         if st.button("View Full Interview History"):
#             st.switch_page("pages/4_History.py")
# else:
#     st.warning("No evaluation found. Please complete an interview first.")
#     if st.button("Go to Interview Page"):
#         st.switch_page("pages/2_Interview.py")

import streamlit as st
import requests

st.set_page_config(page_title="Your Result", page_icon="📊", layout="wide")

# --- Authentication Check ---
if 'access_token' not in st.session_state:
    st.warning("You must be logged in to access this page.")
    # FIXED: Corrected the filename
    st.page_link("Home.py", label="Go to Login Page")
    st.stop()
# --- End of Check ---

API_URL = "http://127.0.0.1:8000"
st.title("📊 Your Evaluation Result")

if "evaluation" in st.session_state:
    st.info(st.session_state.evaluation)
    st.markdown("---")

    st.header("Continue the Conversation")
    if st.button("Ask a Follow-up Question"):
        with st.spinner("Generating follow-up..."):
            # Using the corrected 'last_answer' variable
            payload = {"question": st.session_state.question, "answer": st.session_state.last_answer}
            
            response = requests.post(f"{API_URL}/generate-followup", json=payload)
            st.session_state.question = response.json().get("followup_question")
            del st.session_state.evaluation
            # FIXED: Corrected the filename
            st.switch_page("pages/2_Interview.py")
    
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Practice a New Question"):
            # FIXED: Corrected the filename
            st.switch_page("pages/2_Interview.py")
    with col2:
        if st.button("View Full Interview History"):
            # FIXED: Corrected the filename
            st.switch_page("pages/4_History.py")
else:
    st.warning("No evaluation found. Please complete an interview first.")
    if st.button("Go to Interview Page"):
        # FIXED: Corrected the filename
        st.switch_page("pages/2_Interview.py")