import streamlit as st
import pandas as pd
import plotly.express as px

from core.config import AppConfig

AppConfig.initialize_session_state()
AppConfig.load_global_styles()


st.title("🤖 AI Analyst")
st.caption("Professional Dataset Analysis & Insights")

# -----------------------
# Dataset Check
# -----------------------

if st.session_state["cleaned_data"] is not None:
    df = st.session_state["cleaned_data"]
else:
    df = st.session_state["raw_data"]

if df is None:
    st.warning("Please upload a dataset first.")
    st.stop()

# -----------------------
# KPI Cards
# -----------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Rows", df.shape[0])

with c2:
    st.metric("Columns", df.shape[1])

with c3:
    st.metric("Missing Values", int(df.isnull().sum().sum()))

with c4:
    memory = round(df.memory_usage(deep=True).sum()/1024,2)
    st.metric("Memory", f"{memory} KB")

st.divider()

# -----------------------
# Dataset Preview
# -----------------------

st.subheader("📄 Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)

st.divider()

# -----------------------
# Data Types
# -----------------------

st.subheader("🧾 Data Types")

dtype_df = pd.DataFrame({
    "Column": df.columns,
    "Type": df.dtypes.astype(str)
})

st.dataframe(dtype_df, use_container_width=True)

st.divider()

# -----------------------
# Statistical Summary
# -----------------------

st.subheader("📈 Statistical Summary")

st.dataframe(df.describe(include="all"), use_container_width=True)

st.divider()

# -----------------------
# Missing Values
# -----------------------

st.subheader("🚨 Missing Values")

missing = df.isnull().sum()

missing = missing[missing > 0]

if len(missing) == 0:

    st.success("No Missing Values Found ✅")

else:

    fig = px.bar(
        x=missing.index,
        y=missing.values,
        labels={"x":"Column","y":"Missing"},
        title="Missing Values"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------
# Numeric Analysis
# -----------------------

numeric_cols = df.select_dtypes(include="number").columns

if len(numeric_cols):

    st.subheader("📊 Numeric Analysis")

    column = st.selectbox(
        "Choose Numeric Column",
        numeric_cols
    )

    fig = px.histogram(
        df,
        x=column,
        title=f"{column} Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.box(
        df,
        y=column,
        title=f"{column} Box Plot"
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# -----------------------
# Correlation
# -----------------------

if len(numeric_cols) >= 2:

    st.subheader("🔥 Correlation Heatmap")

    corr = df[numeric_cols].corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------
# Categorical Analysis
# -----------------------

cat_cols = df.select_dtypes(exclude="number").columns

if len(cat_cols):

    st.subheader("📌 Category Analysis")

    cat = st.selectbox(
        "Select Category",
        cat_cols
    )

    vc = df[cat].value_counts().head(10)

    fig = px.bar(
        x=vc.index,
        y=vc.values,
        labels={"x":"Category","y":"Count"}
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------
# AI Summary
# -----------------------

st.subheader("🤖 AI Dataset Summary")

summary = f"""
Dataset contains **{df.shape[0]} rows** and **{df.shape[1]} columns**.

Missing Values: **{int(df.isnull().sum().sum())}**

Duplicate Rows: **{int(df.duplicated().sum())}**

Numeric Columns: **{len(numeric_cols)}**

Categorical Columns: **{len(cat_cols)}**
"""

st.info(summary)