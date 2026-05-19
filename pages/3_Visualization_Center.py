import streamlit as st
import pandas as pd
import numpy as np
import os
import sys

# Ensure utils can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.visualizations import (
    plot_missing_values,
    plot_correlation_heatmap,
    plot_boxplot,
    plot_histogram,
    plot_datatype_pie
)

def load_css():
    css_file = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
    if os.path.exists(css_file):
        with open(css_file, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.set_page_config(page_title="Visualization Center", page_icon="📊", layout="wide")
load_css()

st.markdown("<h1>📊 Visualization Center</h1>", unsafe_allow_html=True)

if st.session_state.get('current_df') is None:
    st.warning("Please upload a dataset first in the 'Upload Dataset' page.")
    st.stop()

df = st.session_state['current_df']
orig_df = st.session_state['original_df']

tab1, tab2, tab3 = st.tabs(["🤖 AI Insights", "📈 Exploratory Charts", "⚖️ Before vs After"])

with tab1:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("💡 Automated Data Insights")
    
    insights = []
    
    # Missing values insight
    missing = df.isnull().sum()
    total_cells = np.prod(df.shape)
    total_missing = missing.sum()
    if total_missing > 0:
        missing_pct = (total_missing / total_cells) * 100
        insights.append(f"⚠️ The dataset contains **{total_missing}** missing values ({missing_pct:.2f}% of total data).")
        top_missing_col = missing.idxmax()
        insights.append(f"📌 Column **'{top_missing_col}'** has the highest number of missing values ({missing[top_missing_col]}).")
    else:
        insights.append("✅ The dataset has no missing values.")
    
    # Duplicates insight
    dupes = df.duplicated().sum()
    if dupes > 0:
        insights.append(f"👯 Found **{dupes}** duplicate rows. Consider removing them in the Cleaning Dashboard.")
    else:
        insights.append("✅ No duplicate rows detected.")
        
    # Skewness/Outlier insight for numeric
    numeric_df = df.select_dtypes(include=[np.number])
    if not numeric_df.empty:
        for col in numeric_df.columns:
            skewness = numeric_df[col].skew()
            if abs(skewness) > 1:
                insights.append(f"📉 Column **'{col}'** is highly skewed (skewness: {skewness:.2f}). Consider normalization or outlier removal.")
                
    for i, insight in enumerate(insights[:7]):  # Limit to 7 insights to avoid clutter
        st.markdown(f"> {insight}")
    st.markdown("</div>", unsafe_allow_html=True)


with tab2:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("Visual Exploration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(plot_missing_values(df), use_container_width=True)
        st.plotly_chart(plot_datatype_pie(df), use_container_width=True)
        
    with col2:
        st.plotly_chart(plot_correlation_heatmap(df), use_container_width=True)
        
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        if numeric_cols:
            dist_col = st.selectbox("Select column for Distribution", numeric_cols)
            st.plotly_chart(plot_histogram(df, dist_col), use_container_width=True)
            st.plotly_chart(plot_boxplot(df, dist_col), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("Comparison: Original vs Cleaned")
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Rows", df.shape[0], delta=df.shape[0] - orig_df.shape[0])
    c2.metric("Columns", df.shape[1], delta=df.shape[1] - orig_df.shape[1])
    
    orig_missing = orig_df.isnull().sum().sum()
    curr_missing = df.isnull().sum().sum()
    c3.metric("Total Missing Values", curr_missing, delta=int(curr_missing - orig_missing), delta_color="inverse")
    
    st.markdown("### Cleaning History Log")
    logs = st.session_state.get('cleaning_logs', [])
    if len(logs) <= 1:
        st.info("No cleaning actions applied yet.")
    else:
        for idx, log in enumerate(logs[1:], 1):
            st.markdown(f"{idx}. {log}")
    st.markdown("</div>", unsafe_allow_html=True)
