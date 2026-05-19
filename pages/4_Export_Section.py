import streamlit as st
import pandas as pd
import io
from fpdf import FPDF
import os
import sys

def load_css():
    css_file = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
    if os.path.exists(css_file):
        with open(css_file, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.set_page_config(page_title="Export Section", page_icon="📥", layout="wide")
load_css()

st.markdown("<h1>📥 Export Section</h1>", unsafe_allow_html=True)

if st.session_state.get('current_df') is None:
    st.warning("Please upload a dataset first in the 'Upload Dataset' page.")
    st.stop()

df = st.session_state['current_df']

def create_pdf_report(logs, original_shape, current_shape):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=16, style='B')
    pdf.cell(200, 10, txt="DataCleaner AI - Cleaning Report", ln=1, align='C')
    
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Original Dataset Shape: {original_shape[0]} rows, {original_shape[1]} cols", ln=1)
    pdf.cell(200, 10, txt=f"Cleaned Dataset Shape: {current_shape[0]} rows, {current_shape[1]} cols", ln=1)
    
    pdf.cell(200, 10, txt="", ln=1)
    pdf.set_font("Arial", size=14, style='B')
    pdf.cell(200, 10, txt="Cleaning History:", ln=1)
    
    pdf.set_font("Arial", size=12)
    for idx, log in enumerate(logs, 1):
        # Handle non-latin characters roughly
        safe_log = log.encode('latin-1', 'replace').decode('latin-1')
        pdf.cell(200, 10, txt=f"{idx}. {safe_log}", ln=1)
        
    return pdf.output(dest='S').encode('latin-1')

st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Download Cleaned Data")
    st.write("Export your processed dataset as a CSV file.")
    
    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False)
    csv_data = csv_buffer.getvalue()
    
    base_name = st.session_state.get('file_name', 'cleaned_data.csv').split('.')[0]
    
    st.download_button(
        label="Download CSV",
        data=csv_data,
        file_name=f"{base_name}_cleaned.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:
    st.subheader("📑 Download Cleaning Report")
    st.write("Export a PDF report detailing all the cleaning steps applied.")
    
    logs = st.session_state.get('cleaning_logs', [])
    orig_shape = st.session_state['original_df'].shape
    curr_shape = df.shape
    
    try:
        pdf_bytes = create_pdf_report(logs, orig_shape, curr_shape)
        st.download_button(
            label="Download PDF Report",
            data=pdf_bytes,
            file_name=f"{base_name}_report.pdf",
            mime="application/pdf",
            use_container_width=True
        )
    except Exception as e:
        st.error(f"Error generating PDF: {e}")

st.markdown("</div>", unsafe_allow_html=True)
