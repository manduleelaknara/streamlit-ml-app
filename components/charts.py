import streamlit as st

def show_charts(df):
    st.write("### Line Chart")
    st.line_chart(df.select_dtypes(include='number'))

    st.write("### Bar Chart")
    st.bar_chart(df.select_dtypes(include='number'))