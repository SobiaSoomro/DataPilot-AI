import streamlit as st


class UI:

    @staticmethod
    def render_hero():
        st.markdown("""
<div style="text-align:center; padding:4rem 1rem 3rem 1rem;">

<span style="
background:rgba(99,102,241,.1);
color:#818CF8;
padding:.4rem 1rem;
border-radius:999px;
font-weight:600;">
⚡ Introducing DataPilot AI v2.0
</span>

<h1 style="
font-size:3.5rem;
margin-top:1.5rem;
background:linear-gradient(135deg,#fff,#A1A1AA);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;">
AI-Powered Data Cleaning, Analytics & Prediction
</h1>

<p style="
font-size:1.2rem;
color:#A1A1AA;
max-width:700px;
margin:auto;
line-height:1.8;">
Upload, clean, analyze, visualize and predict your data using AI-powered automation in one intelligent platform.
</p>

</div>
""", unsafe_allow_html=True)

    @staticmethod
    def render_metric_card(label, value):
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

    @staticmethod
    def render_feature_cards():

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            <div class="feature-card">
                <h3>✨ Clean Engine</h3>
                <p>
                Automatically detects missing values,
                duplicate records and outliers for cleaner datasets.
                </p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div class="feature-card">
                <h3>📈 ML Predictor</h3>
                <p>
                Train Machine Learning models and generate predictions instantly.
                </p>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown("""
            <div class="feature-card">
                <h3>🤖 Gemini AI</h3>
                <p>
                Generate AI-powered insights and understand your dataset faster.
                </p>
            </div>
            """, unsafe_allow_html=True)

    @staticmethod
    def render_stats():

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("⚡ Analysis Speed", "10x Faster")

        with col2:
            st.metric("🤖 ML Models", "3")

        with col3:
            st.metric("📂 Supported Files", "CSV / Excel")

        with col4:
            st.metric("📊 Interactive Charts", "15+")

    @staticmethod
    def render_footer():

        st.markdown("""
        <hr>

        <div style="
        display:flex;
        justify-content:space-between;
        color:gray;
        font-size:14px;">

        <span>© 2026 DataPilot AI</span>

        <span>Built with Python • Streamlit • Scikit-learn • Plotly</span>

        </div>
        """, unsafe_allow_html=True)