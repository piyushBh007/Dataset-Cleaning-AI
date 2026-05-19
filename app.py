import streamlit as st
import os

# Configure the Streamlit page
st.set_page_config(
    page_title="DataCleaner AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Load custom CSS
def load_css():
    css_file = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    if os.path.exists(css_file):
        with open(css_file, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Initialize session state variables
if 'original_df' not in st.session_state:
    st.session_state['original_df'] = None
if 'current_df' not in st.session_state:
    st.session_state['current_df'] = None
if 'cleaning_history' not in st.session_state:
    st.session_state['cleaning_history'] = []  # List of dataframes
if 'cleaning_logs' not in st.session_state:
    st.session_state['cleaning_logs'] = [] # List of strings describing actions
if 'file_name' not in st.session_state:
    st.session_state['file_name'] = ""

# Helper to save state for Undo
def save_history(action_desc):
    if st.session_state['current_df'] is not None:
        # Keep last 5 states to prevent memory issues
        if len(st.session_state['cleaning_history']) > 5:
            st.session_state['cleaning_history'].pop(0)
        st.session_state['cleaning_history'].append(st.session_state['current_df'].copy())
        st.session_state['cleaning_logs'].append(action_desc)

st.session_state['save_history'] = save_history

st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 3rem;">
        <h1 style="font-size: 3.5rem; background: -webkit-linear-gradient(45deg, #38bdf8, #8b5cf6); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">✨ DataCleaner AI</h1>
        <p style="font-size: 1.2rem; color: #94a3b8; margin-top: 1rem;">
            Intelligently detect, analyze, and resolve data quality issues with just a few clicks.<br>
            Upload your dataset from the sidebar to begin your data preprocessing journey.
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="glass-card">
    <h3>🚀 Features</h3>
    <div style="display: flex; gap: 20px; flex-wrap: wrap; margin-top: 20px;">
        <div style="flex: 1; min-width: 200px; padding: 15px; border-left: 3px solid #38bdf8; background: rgba(255,255,255,0.02); border-radius: 0 8px 8px 0;">
            <h4 style="color: #38bdf8; margin:0;">Auto Detection</h4>
            <p style="color: #94a3b8; font-size: 0.9rem; margin-top: 5px;">Automatically detects nulls, duplicates, and extreme outliers.</p>
        </div>
        <div style="flex: 1; min-width: 200px; padding: 15px; border-left: 3px solid #8b5cf6; background: rgba(255,255,255,0.02); border-radius: 0 8px 8px 0;">
            <h4 style="color: #8b5cf6; margin:0;">One-Click Fixes</h4>
            <p style="color: #94a3b8; font-size: 0.9rem; margin-top: 5px;">Resolve complex data issues instantly using best-practice algorithms.</p>
        </div>
        <div style="flex: 1; min-width: 200px; padding: 15px; border-left: 3px solid #10b981; background: rgba(255,255,255,0.02); border-radius: 0 8px 8px 0;">
            <h4 style="color: #10b981; margin:0;">Visual Insights</h4>
            <p style="color: #94a3b8; font-size: 0.9rem; margin-top: 5px;">Interactive before & after dashboards for complete transparency.</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

if st.session_state['current_df'] is None:
    st.info("👈 Please navigate to the 'Upload Dataset' page in the sidebar to get started.")
else:
    st.success(f"✅ Active Dataset: **{st.session_state['file_name']}** ({st.session_state['current_df'].shape[0]} rows, {st.session_state['current_df'].shape[1]} cols)")

