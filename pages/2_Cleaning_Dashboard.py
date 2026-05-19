import streamlit as st
import pandas as pd
import os
import sys

# Ensure utils can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.data_processing import (
    handle_missing_values, 
    remove_duplicates, 
    convert_datatype, 
    handle_outliers, 
    normalize_data
)

def load_css():
    css_file = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
    if os.path.exists(css_file):
        with open(css_file, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.set_page_config(page_title="Cleaning Dashboard", page_icon="🛠️", layout="wide")
load_css()

st.markdown("<h1>🛠️ Cleaning Dashboard</h1>", unsafe_allow_html=True)

if st.session_state.get('current_df') is None:
    st.warning("Please upload a dataset first in the 'Upload Dataset' page.")
    st.stop()

df = st.session_state['current_df']

# Undo / History bar
col1, col2 = st.columns([8, 2])
with col1:
    st.markdown(f"**Current Dataset**: {st.session_state['file_name']} | **Rows**: {df.shape[0]} | **Cols**: {df.shape[1]}")
with col2:
    if len(st.session_state['cleaning_history']) > 1:
        if st.button("↩️ Undo Last Step"):
            # Remove current state
            st.session_state['cleaning_history'].pop()
            st.session_state['cleaning_logs'].pop()
            # Set to previous state
            st.session_state['current_df'] = st.session_state['cleaning_history'][-1].copy()
            st.rerun()

st.markdown("<hr style='border-color: rgba(255,255,255,0.1);'>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🧩 Missing Values", 
    "👯 Duplicates", 
    "🔄 Datatypes", 
    "🎯 Outliers", 
    "📏 Normalization"
])

# 1. Missing Values
with tab1:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("Handle Missing Values")
    missing_cols = df.columns[df.isnull().any()].tolist()
    
    if not missing_cols:
        st.success("No missing values found in the dataset!")
    else:
        st.info(f"Columns with missing values: {', '.join(missing_cols)}")
        col_sel = st.selectbox("Select Column to Impute", missing_cols)
        missing_count = df[col_sel].isnull().sum()
        st.write(f"**{col_sel}** has {missing_count} missing values.")
        
        impute_method = st.selectbox(
            "Select Imputation Method", 
            ["Mean", "Median", "Mode", "Forward Fill", "Drop Rows"]
        )
        
        if st.button("Apply Missing Value Fix"):
            try:
                new_df = handle_missing_values(df, col_sel, impute_method)
                st.session_state['current_df'] = new_df
                if 'save_history' in st.session_state:
                    st.session_state['save_history'](f"Filled missing values in '{col_sel}' using {impute_method}")
                st.success(f"Applied {impute_method} to {col_sel}!")
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
    st.markdown("</div>", unsafe_allow_html=True)


# 2. Duplicates
with tab2:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("Handle Duplicates")
    duplicate_count = df.duplicated().sum()
    
    if duplicate_count == 0:
        st.success("No duplicate rows found!")
    else:
        st.warning(f"Found {duplicate_count} duplicate rows.")
        if st.button("Remove All Duplicates"):
            new_df, removed = remove_duplicates(df)
            st.session_state['current_df'] = new_df
            if 'save_history' in st.session_state:
                st.session_state['save_history'](f"Removed {removed} duplicate rows")
            st.success(f"Successfully removed {removed} duplicates!")
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


# 3. Datatypes
with tab3:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("Correct Datatypes")
    col_sel_dt = st.selectbox("Select Column to Convert", df.columns)
    current_type = str(df[col_sel_dt].dtype)
    st.write(f"Current datatype of **{col_sel_dt}**: `{current_type}`")
    
    target_type = st.selectbox(
        "Convert to",
        ["integer", "float", "string", "category", "datetime"]
    )
    
    if st.button("Convert Datatype"):
        new_df, success, msg = convert_datatype(df, col_sel_dt, target_type)
        if success:
            st.session_state['current_df'] = new_df
            if 'save_history' in st.session_state:
                st.session_state['save_history'](f"Converted '{col_sel_dt}' to {target_type}")
            st.success(f"Successfully converted {col_sel_dt} to {target_type}!")
            st.rerun()
        else:
            st.error(f"Failed to convert: {msg}")
    st.markdown("</div>", unsafe_allow_html=True)


# 4. Outliers
with tab4:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("Handle Outliers")
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    
    if not numeric_cols:
        st.info("No numeric columns found for outlier detection.")
    else:
        col_sel_out = st.selectbox("Select Numeric Column", numeric_cols)
        outlier_method = st.radio("Outlier Detection Method", ["IQR", "Z-score"])
        
        if st.button("Remove Outliers"):
            new_df, removed = handle_outliers(df, col_sel_out, outlier_method)
            st.session_state['current_df'] = new_df
            if 'save_history' in st.session_state:
                st.session_state['save_history'](f"Removed {removed} outliers from '{col_sel_out}' using {outlier_method}")
            st.success(f"Successfully removed {removed} outlier rows!")
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


# 5. Normalization
with tab5:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("Normalize Data")
    numeric_cols_norm = df.select_dtypes(include=['number']).columns.tolist()
    
    if not numeric_cols_norm:
        st.info("No numeric columns found for normalization.")
    else:
        col_sel_norm = st.selectbox("Select Numeric Column to Normalize", numeric_cols_norm)
        norm_method = st.selectbox("Normalization Method", ["Min-Max", "Standard", "Robust"])
        
        if st.button("Apply Normalization"):
            try:
                new_df = normalize_data(df, col_sel_norm, norm_method)
                st.session_state['current_df'] = new_df
                if 'save_history' in st.session_state:
                    st.session_state['save_history'](f"Normalized '{col_sel_norm}' using {norm_method} scaler")
                st.success(f"Successfully applied {norm_method} scaling to {col_sel_norm}!")
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
    st.markdown("</div>", unsafe_allow_html=True)
