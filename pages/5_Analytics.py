import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import re

st.set_page_config(page_title="Your Analytics", page_icon="📈", layout="wide")

# --- Authentication Check ---
if 'access_token' not in st.session_state:
    st.warning("You must be logged in to access this page.")
    # FIXED: Corrected the filename
    st.page_link("Home.py", label="Go to Login Page")
    st.stop()
# --- End of Check ---

API_URL = "http://127.0.0.1:8000"
HEADERS = {"Authorization": f"Bearer {st.session_state.access_token}"}
st.title(f"📈 {st.session_state.username}'s Analytics Dashboard")

# --- Data Fetching and Processing ---
@st.cache_data
def fetch_and_process_data():
    try:
        response = requests.get(f"{API_URL}/history", headers=HEADERS)
        response.raise_for_status()
        data = response.json()
        
        if not data:
            return pd.DataFrame()

        df = pd.DataFrame(data)
        
        def extract_score(evaluation_text):
            match = re.search(r"Score:\s*(\d+)/10", evaluation_text)
            return int(match.group(1)) if match else None
            
        df['score'] = df['evaluation'].apply(extract_score)
        df.dropna(subset=['score'], inplace=True)
        df['score'] = df['score'].astype(int)
        return df

    except requests.exceptions.RequestException:
        st.error("Could not fetch history from the server.")
        return pd.DataFrame()

df = fetch_and_process_data()

# --- Display Analytics ---
if df.empty:
    st.info("No interview data with scores found. Complete some evaluations to see your analytics.")
else:
    st.header("Key Metrics")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Interviews Practiced", len(df))
    with col2:
        st.metric("Average Score", f"{df['score'].mean():.1f}/10")
    with col3:
        st.metric("Best Score", f"{df['score'].max()}/10")

    st.markdown("---")
    
    st.header("Visualizations")
    vis_col1, vis_col2 = st.columns(2)
    
    with vis_col1:
        df_sorted = df.sort_values(by='id')
        fig_line = px.line(
            df_sorted, x='id', y='score', title='Interview Scores Over Time',
            markers=True, labels={'id': 'Interview Session', 'score': 'Score'}
        )
        fig_line.update_yaxes(range=[0, 10])
        st.plotly_chart(fig_line, use_container_width=True)
        
    with vis_col2:
        role_counts = df['role'].value_counts().reset_index()
        role_counts.columns = ['role', 'count']
        fig_pie = px.pie(
            role_counts, names='role', values='count', title='Practice Focus by Role'
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("---")
    
    st.header("Detailed History")
    st.dataframe(df)