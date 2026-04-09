import streamlit as st
import pandas as pd
from components.charts import show_charts

st.title("📊 Data Exploration")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Data Preview")
    st.dataframe(df.head())

    st.write("### Data Info")
    st.write(df.describe())

    if st.checkbox("Show Charts"):
        show_charts(df)