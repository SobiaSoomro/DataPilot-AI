import streamlit as st
import pandas as pd
import plotly.express as px

from core.config import AppConfig
from ml.predictor import Predictor

# -----------------------
# Initialize
# -----------------------
AppConfig.initialize_session_state()
AppConfig.load_global_styles()

st.title("🔮 Predictive Analytics")
st.caption("Train Machine Learning models on your dataset")

# -----------------------
# Dataset Check
# -----------------------

df = (
    st.session_state["cleaned_data"]
    if st.session_state["cleaned_data"] is not None
    else st.session_state["raw_data"]
)

if df is None:
    st.warning("Please upload a dataset first.")
    st.stop()

# -----------------------
# Dataset Info
# -----------------------

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Rows", df.shape[0])

with c2:
    st.metric("Columns", df.shape[1])

with c3:
    st.metric(
        "Numeric Columns",
        len(df.select_dtypes(include="number").columns)
    )

st.divider()

# -----------------------
# Select Target
# -----------------------

numeric_cols = df.select_dtypes(include="number").columns.tolist()

if len(numeric_cols) < 2:
    st.error("Dataset must contain at least two numeric columns.")
    st.stop()

target = st.selectbox(
    "🎯 Select Target Column",
    numeric_cols
)

algorithm = st.selectbox(
    "🤖 Select ML Algorithm",
    [
        "Linear Regression",
        "Decision Tree",
        "Random Forest"
    ]
)

st.divider()

# -----------------------
# Train
# -----------------------

if st.button("🚀 Train Model", use_container_width=True):

    with st.spinner("Training model..."):

        results = Predictor.train(
            df,
            target,
            algorithm
        )
    st.session_state["prediction_results"] = results
    st.success("Model trained successfully!")

    st.divider()

    # -----------------------
    # Metrics
    # -----------------------

    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric(
            "R² Score",
            round(results["r2"], 3)
        )

    with m2:
        st.metric(
            "MAE",
            round(results["mae"], 3)
        )

    with m3:
        st.metric(
            "RMSE",
            round(results["rmse"], 3)
        )

    st.divider()

    # -----------------------
    # Actual vs Predicted
    # -----------------------

    plot_df = pd.DataFrame({
        "Actual": results["actual"].values,
        "Predicted": results["predicted"]
    })

    fig = px.scatter(
        plot_df,
        x="Actual",
        y="Predicted",
        title="Actual vs Predicted"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------
    # AI Summary
    # -----------------------

    st.subheader("🤖 AI Prediction Summary")

    if results["r2"] > 0.90:

        st.success(
            "Excellent model performance. "
            "Predictions are highly accurate."
        )

    elif results["r2"] > 0.70:

        st.info(
            "Good model performance. "
            "Predictions are reliable."
        )

    elif results["r2"] > 0.50:

        st.warning(
            "Average model performance. "
            "Feature engineering may improve results."
        )

    else:

        st.error(
            "Poor model performance. "
            "Consider cleaning data or selecting another target."
        )