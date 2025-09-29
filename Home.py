# 1_🏠_Home.py
import streamlit as st
import requests

st.set_page_config(page_title="Welcome", page_icon="👋", layout="centered")

# --- Custom CSS for professional styling ---
st.markdown("""
<style>
    /* Main container and card styling */
    .st-emotion-cache-1r6slb0 { /* This is the class for st.container(border=True) */
        border-radius: 20px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Bigger headers */
    h1 {
        font-size: 2.5em !important;
    }
    h2 {
        font-size: 2em !important;
    }
    h3 {
        font-size: 1.5em !important;
    }

    /* Button styling and hover effect */
    .stButton > button {
        border-radius: 10px;
        transition: all 0.2s ease-in-out;
        border: 1px solid #00aaff;
    }
    .stButton > button:hover {
        transform: scale(1.02);
        background-color: #00aaff;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


API_URL = "http://127.0.0.1:8000"

st.title("Welcome to the 🤖 AI Interview Agent")

if 'access_token' in st.session_state:
    st.success(f"You are logged in as **{st.session_state.username}**!")
    if st.button("Go to Interview Room"):
        # Corrected filename to include emoji
        st.switch_page("pages/2_Interview.py")
else:
    st.info("Please log in or sign up to continue.")
    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        st.header("Login")
        login_username = st.text_input("Username", key="login_user")
        login_password = st.text_input("Password", type="password", key="login_pass")
        if st.button("Login"):
            if login_username and login_password:
                try:
                    response = requests.post(f"{API_URL}/token", data={"username": login_username, "password": login_password})
                    if response.status_code == 200:
                        st.session_state.access_token = response.json().get("access_token")
                        st.session_state.username = login_username
                        st.rerun()
                    else:
                        st.error(f"Login failed: {response.json().get('detail')}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Could not connect to the server: {e}")
            else:
                st.warning("Please enter both username and password.")

    with signup_tab:
        st.header("Sign Up")
        signup_username = st.text_input("Choose a Username", key="signup_user")
        signup_password = st.text_input("Choose a Password", type="password", key="signup_pass")
        if st.button("Sign Up"):
            if signup_username and signup_password:
                try:
                    response = requests.post(f"{API_URL}/users/", json={"username": signup_username, "password": signup_password})
                    if response.status_code == 200:
                        st.success("Account created successfully! Please log in.")
                    else:
                        st.error(f"Sign-up failed: {response.json().get('detail')}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Could not connect to the server: {e}")
            else:
                st.warning("Please choose a username and password.")        

# hopefully it will be dne now
# please work 