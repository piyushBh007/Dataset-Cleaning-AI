# ✨ DataCleaner AI

DataCleaner AI is a modern, AI-powered web application built with Streamlit that automatically detects and resolves data quality issues in your datasets. It provides an interactive visual dashboard with a futuristic dark theme and glassmorphism design.

## 🚀 Features

- **Upload & Preview:** Seamlessly upload `.csv` or `.xlsx` files and get an instant overview of your data's shape, memory usage, and missing value count.
- **Intelligent Cleaning:**
  - **Missing Values:** Impute data using Mean, Median, Mode, Forward Fill, or drop the rows.
  - **Duplicates:** Detect and remove duplicate rows with a single click.
  - **Datatypes:** Automatically detects and allows conversion of column datatypes (e.g., `string` to `datetime`, `object` to `category`).
  - **Outliers:** Filter out extreme values using Interquartile Range (IQR) or Z-score methods.
  - **Normalization:** Scale your numerical data using Min-Max, Standard, or Robust scaling.
- **Interactive Visualizations:** Dynamically generate missing value bar charts, correlation heatmaps, boxplots, and histograms using Plotly.
- **AI Insights:** Rule-based automated insights summarize dataset health, skewness, and major issues.
- **Before & After Dashboard:** Compare the original dataset footprint to the cleaned version.
- **Export & Report:** Download the cleaned dataset as a CSV and a summary PDF report documenting the exact transformations applied.
- **Undo History:** Made a mistake? Use the undo button to revert the dataset to its previous state (maintains up to 5 history states).

## 🛠️ Tech Stack

- **Frontend:** Streamlit, Custom CSS (Glassmorphism)
- **Data Processing:** Pandas, NumPy, Scikit-learn
- **Visualization:** Plotly
- **Reporting:** FPDF

## 💻 Installation

1. **Clone the repository** (or download the files):
   ```bash
   git clone https://github.com/piyushBh007/Dataset-Cleaning-AI.git
   cd Dataset-Cleaning-AI
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

1. Start the Streamlit server:
   ```bash
   python -m streamlit run app.py
   ```
2. Your default web browser will open automatically at `http://localhost:8501`.
3. Navigate to the **Upload Dataset** page from the sidebar to begin.
4. Upload your dataset and navigate through the Cleaning Dashboard, Visualization Center, and Export pages.

## 📂 Project Structure

```
Dataset-Cleaning-AI/
│
├── app.py                     # Main Streamlit application entry point
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
│
├── assets/
│   └── style.css              # Custom styling (Dark mode, Glassmorphism)
│
├── pages/
│   ├── 1_Upload_Dataset.py    # File upload and data overview interface
│   ├── 2_Cleaning_Dashboard.py# Data cleaning tools (Nulls, Duplicates, Outliers)
│   ├── 3_Visualization_Center.py # Interactive Plotly charts & AI Insights
│   └── 4_Export_Section.py    # CSV and PDF report export interface
│
└── utils/
    ├── data_processing.py     # Pandas & Scikit-learn data manipulation functions
    └── visualizations.py      # Plotly graph generating functions
```
