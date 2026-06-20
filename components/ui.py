# components/ui.py
import streamlit as st

class UI:
    @staticmethod
    def render_hero():
        """Renders premium SaaS gradient Hero Banner."""
        st.markdown("""
            <div style="text-align: center; padding: 4rem 1rem 3rem 1rem;">
                <span style="background: rgba(99, 102, 241, 0.1); color: #818CF8; border: 1px solid rgba(99, 102, 241, 0.2); border-radius: 9999px; padding: 0.4rem 1rem; font-size: 0.85rem; font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase;">
                    ⚡ Introducing DataPilot AI v2.0
                </span>
                <h1 style="font-size: 3.5rem; margin-top: 1.5rem; background: linear-gradient(135deg, #FFFFFF 0%, #A1A1AA 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                    Navigate Your Data with AI Precision
                </h1>
                <p style="font-size: 1.25rem; color: #A1A1AA; max-width: 600px; margin: 1rem auto 2rem auto; line-height: 1.6;">
                    The ultimate dark-themed SaaS pipeline to upload, profile, auto-clean, forecast, and conversationalize your business datasets instantly.
                </p>
            </div>
        """, unsafe_allow_html=True)

    @staticmethod
    def render_metric_card(label: str, value: str, delta: str = "", delta_type: str = "up"):
        """Renders a beautifully styled Dark-Theme KPI metric card."""
        delta_class = "delta-up" if delta_type == "up" else "delta-down"
        delta_sign = "+" if delta_type == "up" and delta else ""
        delta_html = f'<div class="metric-delta {delta_class}">{delta_sign}{delta}</div>' if delta else ""
        
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                {delta_html}
            </div>
        """, unsafe_allow_html=True)

    @staticmethod
    def render_feature_cards():
        """Renders structured Stripe-style service feature cards."""
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
                <div class="feature-card">
                    <h3 style="color: #818CF8; margin-top: 0;">✨ Clean Engine</h3>
                    <p style="color: #A1A1AA; font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                        Auto-detect missing values, duplicated entries, and heavy anomalies instantly with one-click data pipeline scrubs.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
                <div class="feature-card">
                    <h3 style="color: #818CF8; margin-top: 0;">📈 Scikit Predictor</h3>
                    <p style="color: #A1A1AA; font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                        Synthesize machine learning models under the hood. Perform robust linear trends and multi-step forecasts.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown("""
                <div class="feature-card">
                    <h3 style="color: #818CF8; margin-top: 0;">💬 Gemini Copilot</h3>
                    <p style="color: #A1A1AA; font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                        Ask natural-language structural questions. Get production-level analytical insights and interactive scripts.
                    </p>
                </div>
            """, unsafe_allow_html=True)

    @staticmethod
    def render_footer():
        """Renders professional footer with legal attributes."""
        st.markdown("""
            <hr style="border: 0; height: 1px; background: rgba(39, 39, 42, 0.8); margin: 5rem 0 2rem 0;">
            <div style="display: flex; justify-content: space-between; align-items: center; padding-bottom: 2rem;">
                <p style="font-size: 0.85rem; color: #71717A;">© 2026 DataPilot AI Inc. All rights reserved.</p>
                <p style="font-size: 0.85rem; color: #71717A;">Designed to Stripe, Linear & Notion aesthetics.</p>
            </div>
        """, unsafe_allow_html=True)