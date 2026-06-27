import streamlit as st
from core.config import AppConfig
from core.data_processor import DataProcessor

AppConfig.load_global_styles()

st.title("🧹 Data Cleaning Center")
st.caption("Professional AI Data Cleaning Pipeline")

if st.session_state["raw_data"] is None:
    st.warning("Please upload a dataset first.")
    st.stop()

raw_df = st.session_state["raw_data"]
st.write(raw_df.dtypes) 

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric(
        "Rows",
        raw_df.shape[0]
    )

with col2:
    st.metric(
        "Columns",
        raw_df.shape[1]
    )

with col3:
    st.metric(
        "Missing Values",
        int(raw_df.isnull().sum().sum())
    )

with col4:
    st.metric(
        "Duplicate Rows",
        int(raw_df.duplicated().sum())
    )

st.divider()

st.subheader("Cleaning Options")

fill_strategy = st.selectbox(
    "Fill Missing Values",
    [
        "mean",
        "median",
        "zero"
    ]
)

drop_duplicates = st.checkbox(
    "Remove Duplicate Rows",
    value=True
)

remove_outliers = st.checkbox(
    "Remove Outliers (IQR)",
    value=False
)

if st.button("🚀 Clean Dataset"):
    cleaned = DataProcessor.auto_clean(
        raw_df,
        fill_missing=fill_strategy,
        drop_dupes=drop_duplicates,
        remove_outliers=remove_outliers
    )

    score, details = DataProcessor.calculate_health_score(cleaned)

    st.session_state["cleaned_data"] = cleaned
    st.session_state["health_score"] = score
    st.session_state["health_details"] = details

    st.success("Dataset cleaned successfully!")

    left, right = st.columns(2)

    with left:
        st.subheader("Original Dataset")
        st.dataframe(raw_df.head(), use_container_width=True)

    with right:
        st.subheader("Cleaned Dataset")
        st.dataframe(cleaned.head(), use_container_width=True)

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Health Score", f"{score}%")

    with c2:
        st.metric("Missing", details["missing_values"])

    with c3:
        st.metric("Duplicates", details["duplicates"])
