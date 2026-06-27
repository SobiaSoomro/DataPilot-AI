import streamlit as st
from core.config import AppConfig
from core.data_processor import DataProcessor
from components.ui import UI

# -----------------------
# Page Configuration
# -----------------------
st.set_page_config(
    page_title="DataPilot AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------
# Initialize
# -----------------------
AppConfig.initialize_session_state()
AppConfig.load_global_styles()

# -----------------------
# Sidebar
# -----------------------
with st.sidebar:
    ##st.title("🚀 DataPilot AI")
    st.image("assets/logo.jpg", width=90)

    st.title("DataPilot AI")

    st.caption("AI Powered Analytics Platform")

    st.divider()

    st.subheader("👤 User")

    st.info("Sobia Soomro")

    st.divider()

    st.subheader("⚙ Settings")

    api_key = st.text_input(
        "Gemini API Key",
        value=st.session_state["gemini_api_key"],
        type="password"
    )

    if api_key:
        st.session_state["gemini_api_key"] = api_key

    st.divider()

    st.subheader("📊 Dataset Status")

    if st.session_state["raw_data"] is None:

        st.warning("No Dataset")

        st.metric("Health Score", "--")

        st.metric("Rows", "--")

        st.metric("Columns", "--")

    else:

        df = st.session_state["raw_data"]

        st.success(st.session_state["file_name"])

        st.metric(
            "Health Score",
            f'{st.session_state["health_score"]}%'
        )

        st.metric(
            "Rows",
            df.shape[0]
        )

        st.metric(
            "Columns",
            df.shape[1]
        )

    st.divider()

    st.caption("Version 2.0 Enterprise")
# -----------------------
# Landing Page
# -----------------------

UI.render_hero()

st.markdown("""
## ✨ Everything you need for Data Analysis

Professional AI-powered toolkit for students,
researchers, businesses and analysts.
""")

UI.render_feature_cards()
UI.render_stats()
st.markdown("---")

st.markdown("""
# 📂 Upload Your Dataset

Upload any CSV or Excel file.

DataPilot AI will automatically:

✅ Clean Data

✅ Analyze Dataset

✅ Generate Charts

✅ Detect Outliers

✅ Predict Trends

✅ Generate AI Insights
""")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel",
    type=["csv","xlsx","xls"]
)

if uploaded_file is not None:
    st.balloons()
    try:

        df = DataProcessor.load_file(uploaded_file)

        st.session_state["raw_data"] = df
        st.session_state["cleaned_data"] = df.copy()
        st.session_state["file_name"] = uploaded_file.name

        score, details = DataProcessor.calculate_health_score(df)

        st.session_state["health_score"] = score
        st.session_state["health_details"] = details

        st.success("Dataset Loaded Successfully ✅")

        st.dataframe(df.head(), use_container_width=True)

        col1,col2,col3,col4 = st.columns(4)

        with col1:
            st.metric("Rows", details["total_rows"])

        with col2:
            st.metric("Columns", details["total_columns"])

        with col3:
            st.metric("Missing", details["missing_values"])

        with col4:
            st.metric("Health Score", f"{score}%")

    except Exception as e:

        st.error(e)

st.markdown("---")
st.divider()

st.markdown("""
## 🚀 Why DataPilot AI?

✅ Automated Data Cleaning

✅ AI Dataset Analysis

✅ Machine Learning Prediction

✅ Interactive Dashboard

✅ CSV & PDF Report Export

✅ AI-Powered Insights
""")
UI.render_footer()