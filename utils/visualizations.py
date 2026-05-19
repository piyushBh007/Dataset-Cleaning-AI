import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

def plot_missing_values(df):
    """Plots a bar chart of missing values per column."""
    missing = df.isnull().sum()
    missing = missing[missing > 0].sort_values(ascending=False)
    
    if missing.empty:
        fig = go.Figure()
        fig.add_annotation(text="No missing values found!", showarrow=False, font=dict(size=20, color="#38bdf8"))
        fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        return fig

    fig = px.bar(
        x=missing.index, y=missing.values, 
        labels={'x': 'Columns', 'y': 'Missing Count'},
        title="Missing Values by Column",
        color=missing.values,
        color_continuous_scale="Purpor"
    )
    fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    return fig

def plot_correlation_heatmap(df):
    """Plots a correlation heatmap for numeric columns."""
    numeric_df = df.select_dtypes(include=[np.number])
    if numeric_df.empty or len(numeric_df.columns) < 2:
        fig = go.Figure()
        fig.add_annotation(text="Not enough numeric columns for correlation", showarrow=False, font=dict(size=16, color="#94a3b8"))
        fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        return fig
    
    corr = numeric_df.corr()
    fig = px.imshow(
        corr, text_auto=True, aspect="auto",
        color_continuous_scale="RdBu_r",
        title="Correlation Heatmap"
    )
    fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    return fig

def plot_boxplot(df, col):
    """Plots a boxplot for outlier detection."""
    if not pd.api.types.is_numeric_dtype(df[col]):
        return None
    fig = px.box(df, y=col, title=f"Boxplot of {col}", points="outliers", color_discrete_sequence=["#38bdf8"])
    fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    return fig

def plot_histogram(df, col):
    """Plots a histogram for data distribution."""
    if not pd.api.types.is_numeric_dtype(df[col]):
        return None
    fig = px.histogram(df, x=col, title=f"Distribution of {col}", color_discrete_sequence=["#8b5cf6"], marginal="box")
    fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    return fig

def plot_datatype_pie(df):
    """Plots a pie chart of datatype distribution."""
    dtypes = df.dtypes.astype(str).value_counts().reset_index()
    dtypes.columns = ['Data Type', 'Count']
    fig = px.pie(dtypes, values='Count', names='Data Type', title='Datatype Distribution', hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    return fig
