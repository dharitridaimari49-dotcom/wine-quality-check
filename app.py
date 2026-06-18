import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Advanced Wine Dashboard", layout="wide")
st.title("Advanced Wine Data Dashboard")
st.sidebar.title("Controls")
file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

if file:
    df = pd.read_csv(file)
else:
    df = pd.read_csv("wine.csv")
st.sidebar.subheader("Filters")

columns = df.columns.tolist()

selected_columns = st.sidebar.multiselect("Select Columns", columns, default=columns)

df = df[selected_columns]

for col in df.select_dtypes(include='number').columns:
    min_val = float(df[col].min())
    max_val = float(df[col].max())

    user_range = st.sidebar.slider(f"{col}", min_val, max_val, (min_val, max_val))

    df = df[(df[col] >= user_range[0]) & (df[col] <= user_range[1])]

tab1, tab2, tab3 = st.tabs(["Overview", "Visualization", "Download"])

with tab1:
    st.subheader("Dataset Overview")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Shape:", df.shape)
        st.dataframe(df.head())

    with col2:
        st.dataframe(df.describe())

with tab2:
    st.subheader("Interactive Charts")

    chart_type = st.selectbox(
        "Select Chart",
        ["Histogram", "Scatter", "Box"]
    )

    x_col = st.selectbox("X-axis", df.columns)
    y_col = st.selectbox("Y-axis", df.columns)

    if chart_type == "Histogram":
        fig = px.histogram(df, x=x_col)

    elif chart_type == "Scatter":
        fig = px.scatter(df, x=x_col, y=y_col)

    elif chart_type == "Box":
        fig = px.box(df, x=x_col, y=y_col)

    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.subheader("Download Filtered Data")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download CSV",
        csv,
        "filtered_wine_data.csv",
        "text/csv"
    )