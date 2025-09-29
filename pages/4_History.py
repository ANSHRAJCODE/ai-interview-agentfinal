import streamlit as st
import requests

st.set_page_config(page_title="Interview History", page_icon="📜", layout="wide")

# --- Authentication Check ---
if 'access_token' not in st.session_state:
    st.warning("You must be logged in to access this page.")
    # FIXED: Corrected the filename
    st.page_link("Home.py", label="Go to Login Page")
    st.stop()
# --- End of Check ---

API_URL = "http://127.0.0.1:8000"
HEADERS = {"Authorization": f"Bearer {st.session_state.access_token}"}
st.title(f"📜 {st.session_state.username}'s Full Interview History")

# --- Button to navigate to Analytics ---
if st.button("📊 Go to Analytics Dashboard"):
    # FIXED: Corrected the filename
    st.switch_page("pages/5_Analytics.py")

st.markdown("---")

try:
    history_response = requests.get(f"{API_URL}/history", headers=HEADERS)
    history_response.raise_for_status()
    history_data = history_response.json()

    if not history_data:
        st.info("No interview history found. Complete an evaluation on the main page to see it here.")
    else:
        # Show the most recent interviews first
        for item in reversed(history_data):
            with st.expander(f"Interview #{item['id']} - {item['role']} in {item['field']}"):
                st.success(f"**Question:** {item['question']}")
                st.text_area("Your Answer", value=item['answer'], height=150, disabled=True, key=f"ans_{item['id']}")
                st.info(f"**Evaluation:**\n{item['evaluation']}")

except requests.exceptions.RequestException:
    st.warning("Could not fetch history. Is the backend server running?")