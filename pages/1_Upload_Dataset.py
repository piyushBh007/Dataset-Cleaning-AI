import streamlit as st
import pandas as pd
import os
import sys

# Ensure utils can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Load custom CSS
def load_css():
    css_file = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
    if os.path.exists(css_file):
        with open(css_file, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.set_page_config(page_title="Upload Dataset", page_icon="📁", layout="wide")
load_css()

st.markdown("<h1 style='color: #f8fafc;'>📁 Upload Dataset</h1>", unsafe_allow_html=True)

st.markdown("<div class='glass-card'>Upload your CSV or Excel dataset to begin the cleaning process.</div>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx"])

if uploaded_file is not None:
    try:
        # Load dataset
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        elif uploaded_file.name.endswith(".xlsx"):
            df = pd.read_excel(uploaded_file)
        
        # Determine if new file
        if st.session_state.get('file_name') != uploaded_file.name:
            st.session_state['file_name'] = uploaded_file.name
            st.session_state['original_df'] = df.copy()
            st.session_state['current_df'] = df.copy()
            st.session_state['cleaning_history'] = [df.copy()]
            st.session_state['cleaning_logs'] = [f"Uploaded file: {uploaded_file.name}"]
            st.success("File uploaded successfully!")
        
        # Display dataset info
        st.markdown("### 📊 Dataset Overview")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Rows", df.shape[0])
        col2.metric("Columns", df.shape[1])
        
        memory_usage = df.memory_usage(deep=True).sum() / (1024 ** 2)
        col3.metric("Memory Usage", f"{memory_usage:.2f} MB")
        col4.metric("Missing Values", df.isnull().sum().sum())
        
        st.markdown("### 🔍 Data Preview")
        st.dataframe(st.session_state['current_df'].head(100), use_container_width=True)
        
        st.markdown("### 📋 Column Data Types")
        dtypes_df = pd.DataFrame(df.dtypes, columns=['Data Type']).reset_index()
        dtypes_df.rename(columns={'index': 'Column Name'}, inplace=True)
        dtypes_df['Data Type'] = dtypes_df['Data Type'].astype(str)
        st.dataframe(dtypes_df, use_container_width=True)

    except Exception as e:
        st.error(f"Error loading file: {e}")

else:
    if st.session_state.get('current_df') is not None:
        st.info(f"Currently active file: **{st.session_state['file_name']}**")
        if st.button("Clear Dataset"):
            st.session_state['original_df'] = None
            st.session_state['current_df'] = None
            st.session_state['cleaning_history'] = []
            st.session_state['cleaning_logs'] = []
            st.session_state['file_name'] = ""
            st.rerun()
