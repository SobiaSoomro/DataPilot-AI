# app.py
import streamlit as st
from core.config import AppConfig
from core.data_processor import DataProcessor
from components.ui import UI

# Configure Streamlit page options immediately
st.set_page_config(
    page_title="DataPilot AI • SaaS Engine",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize systems
AppConfig.initialize_session_state()
AppConfig.load_global_styles()

# Sidebar Setup
with st.sidebar:
    st.image("https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=500&auto=format&fit=crop&q=60" , use_container_width=True)
    st.markdown("### Configuration Center")
    api_key_input = st.text_input("Gemini API Key", value=st.session_state["gemini_api_key"], type="password", placeholder="Enter AI Credentials...")
    
    if api_key_input:
        st.session_state["gemini_api_key"] = api_key_input
        st.success("API key registered!")
        
    st.info("💡 Get started by uploading your dataset in the container block in the main workspace.")

# Render Landing Page layout
UI.render_hero()
UI.render_feature_cards()

st.markdown("<h2 style='text-align: center; margin-top: 4rem;'>🚀 Start Navigating Your Data</h2>", unsafe_allow_html=True)

# Central Uploader Interface
upload_col_1, upload_col_2, upload_col_3 = st.columns([1, 2, 1])
with upload_col_2:
    uploaded_file = st.file_uploader("Drop CSV or Excel Sheet here...", type=["csv", "xlsx", "xls"])
    
    if uploaded_file is not None:
        try:
            # Load Data inside core processor
            df = DataProcessor.load_file(uploaded_file)
            st.session_state["raw_data"] = df
            st.session_state["cleaned_data"] = df.copy() # Set initially
            st.session_state["file_name"] = uploaded_file.name
            
            # Recalculate indicators
            score, details = DataProcessor.calculate_health_score(df)
            st.session_state["health_score"] = score
            st.session_state["health_details"] = details
            
            st.toast("⚡ File integrated and evaluated successfully!", icon="🔥")
            st.success(f"Successfully integrated '{uploaded_file.name}' — Click 'Dashboard' in sidebar to run diagnostic analysis.")
            
            # Interactive redirect button visual
            st.info("👈 Open the sidebar navigation menu to jump to the Dashboard!")
        except Exception as e:
            st.error(f"Error parsing file: {str(e)}")

# Active status indicators
if st.session_state["raw_data"] is not None:
    st.markdown("---")
    status_col_1, status_col_2 = st.columns(2)
    with status_col_1:
        st.subheader("📁 Currently Active File")
        st.info(f"Filename: `{st.session_state['file_name']}`  \nDimensions: `{st.session_state['raw_data'].shape[0]} rows x {st.session_state['raw_data'].shape[1]} columns`")
    with status_col_2:
        st.subheader("🩺 Dynamic System Health Score")
        score = st.session_state["health_score"]
        st.metric(label="Dataset Quality Indicator", value=f"{score}%")

UI.render_footer()