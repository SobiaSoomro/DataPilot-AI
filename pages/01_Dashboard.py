import streamlit as st
import plotly.express as px

from core.config import AppConfig
from components.ui import UI

AppConfig.initialize_session_state()
AppConfig.load_global_styles()

st.title("📊 DataPilot AI Dashboard")
st.caption("AI Powered Data Cleaning, Analysis & Machine Learning Platform")

# -----------------------
# Dataset Check
# -----------------------

if st.session_state["raw_data"] is None:
    st.warning("Please upload a dataset first.")
    st.stop()

df = (
    st.session_state["cleaned_data"]
    if st.session_state["cleaned_data"] is not None
    else st.session_state["raw_data"]
)

details = st.session_state["health_details"]
score = st.session_state["health_score"]

# -----------------------
# KPI Cards
# -----------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    UI.render_metric_card("Rows", details.get("total_rows", df.shape[0]))

with c2:
    UI.render_metric_card("Columns", details.get("total_columns", df.shape[1]))

with c3:
    UI.render_metric_card("Health Score", f"{score}%")

with c4:
    UI.render_metric_card(
        "Missing Values",
        details.get("missing_values", 0)
    )

st.divider()

c5, c6, c7, c8 = st.columns(4)

with c5:
    UI.render_metric_card(
        "Duplicate Rows",
        details.get("duplicates", 0)
    )

with c6:
    UI.render_metric_card(
        "Outliers",
        details.get("estimated_outliers", 0)
    )

with c7:
    UI.render_metric_card(
        "Numeric Columns",
        len(df.select_dtypes(include="number").columns)
    )

with c8:
    UI.render_metric_card(
        "Categorical",
        len(df.select_dtypes(exclude="number").columns)
    )

st.divider()

# -----------------------
# Dataset Info
# -----------------------

left, right = st.columns([2,1])

with left:

    st.subheader("📁 Dataset Information")

    st.write(f"**File Name:** {st.session_state.get('file_name','Dataset')}")

    st.write(f"**Rows:** {df.shape[0]}")

    st.write(f"**Columns:** {df.shape[1]}")

    memory = round(df.memory_usage(deep=True).sum()/1024,2)

    st.write(f"**Memory Usage:** {memory} KB")

with right:

    st.subheader("🤖 AI Status")

    if st.session_state.get("prediction_results") is None:
        st.warning("Model not trained yet.")
    else:
        st.success("ML Model Trained ✅")

st.divider()

# -----------------------
# Distribution
# -----------------------

numeric_cols = []

for col in df.select_dtypes(include="number").columns:

    name = col.lower()

    if any(x in name for x in ["phone","mobile","cnic","whatsapp"]):
        continue

    numeric_cols.append(col)

if numeric_cols:

    st.subheader("📈 Numeric Distribution")

    selected = st.selectbox(
        "Choose Numeric Column",
        numeric_cols
    )

    fig = px.histogram(
        df,
        x=selected,
        template="plotly_dark",
        color_discrete_sequence=["#6366F1"]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# -----------------------
# Preview
# -----------------------

st.subheader("📄 Dataset Preview")

st.dataframe(
    df.head(20),
    use_container_width=True,
    height=450
)

st.divider()

# -----------------------
# AI Summary
# -----------------------

st.subheader("🤖 AI Summary")

st.info(
f"""
✅ Dataset Loaded Successfully

• Rows : {df.shape[0]}

• Columns : {df.shape[1]}

• Health Score : {score}%

• Missing Values : {details.get('missing_values',0)}

• Duplicate Rows : {details.get('duplicates',0)}

• Numeric Columns : {len(df.select_dtypes(include='number').columns)}

• Categorical Columns : {len(df.select_dtypes(exclude='number').columns)}
"""
)