# core/config.py
import streamlit as st
import os

class AppConfig:
    APP_NAME = "DataPilot AI"
    THEME_COLOR_PRIMARY = "#6366F1"
    THEME_COLOR_SECONDARY = "#4F46E5"
    BACKGROUND_DARK = "#09090B"
    CARD_BG = "#18181B"
    BORDER_COLOR = "#27272A"
    
    @staticmethod
    def initialize_session_state():
        """Initializes global session states safely."""
        defaults = {
            "raw_data": None,
            "cleaned_data": None,
            "file_name": "",
            "health_score": 100,
            "health_details": {},
            "prediction_results": None,
            "gemini_api_key": os.getenv("GEMINI_API_KEY", ""),
            "chat_history": [],
            "forecast_results": None,
            "anomalies_detected": None
        }
        for key, val in defaults.items():
            if key not in st.session_state:
                st.session_state[key] = val

    @staticmethod
    def load_global_styles():
        """Injects custom global styling safely."""
        css_path = os.path.join("assets", "style.css")
        if os.path.exists(css_path):
            with open(css_path, "r") as f:
                st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
        else:
            # Fallback inline basic styles if style.css file is not found
            st.markdown("""
                <style>
                    .stApp { background-color: #09090B; color: #F4F4F5; }
                </style>
            """, unsafe_allow_html=True)