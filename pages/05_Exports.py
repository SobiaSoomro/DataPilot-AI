import streamlit as st
import pandas as pd
from utils.exporter import Exporter
from core.config import AppConfig

AppConfig.initialize_session_state()
AppConfig.load_global_styles()

st.title("📦 Exports")
st.caption("Download cleaned datasets and ML results")

# -----------------------
# Dataset
# -----------------------

df = (
    st.session_state["cleaned_data"]
    if st.session_state["cleaned_data"] is not None
    else st.session_state["raw_data"]
)

if df is None:
    st.warning("Please upload a dataset first.")
    st.stop()

st.subheader("📁 Dataset Export")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Clean Dataset (CSV)",
    data=csv,
    file_name="cleaned_dataset.csv",
    mime="text/csv",
    use_container_width=True
)

st.divider()

# -----------------------
# Health Score
# -----------------------

if st.session_state.get("health_score") is not None:

    st.subheader("❤️ Dataset Health")

    st.metric(
        "Health Score",
        f'{st.session_state["health_score"]}%'
    )

    details = st.session_state["health_details"]

    st.json(details)

st.divider()
# -----------------------
# Prediction Results
# -----------------------

if st.session_state.get("prediction_results") is not None:

    results = st.session_state["prediction_results"]

    prediction_df = pd.DataFrame({
        "Actual": results["actual"].values,
        "Predicted": results["predicted"]
    })

    prediction_csv = prediction_df.to_csv(index=False).encode("utf-8")

    st.subheader("🤖 Prediction Results")

    st.download_button(
        "⬇ Download Predictions",
        prediction_csv,
        "predictions.csv",
        "text/csv",
        use_container_width=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("R² Score", round(results["r2"], 3))

    with c2:
        st.metric("MAE", round(results["mae"], 3))

    with c3:
        st.metric("RMSE", round(results["rmse"], 3))

    st.divider()

    # -----------------------
    # PDF Report
    # -----------------------

    st.subheader("📄 PDF Report")

    pdf_path = Exporter.generate_report(
        df,
        st.session_state["health_score"],
        st.session_state["health_details"],
        results
    )

    with open(pdf_path, "rb") as pdf:

        st.download_button(
            label="⬇ Download PDF Report",
            data=pdf,
            file_name="DataPilot_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

else:

    st.info("Train a model first to download prediction results.")