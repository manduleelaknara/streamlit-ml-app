import streamlit as st
import pandas as pd
import pickle
import os

st.title("🤖 Predictions")

uploaded_file = st.file_uploader("Upload CSV for Prediction", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Data Preview:")
    st.dataframe(df.head())

    if st.button("Predict"):
        try:
            
            if not os.path.exists("models/classifier.pkl"):
                st.error("Model file not found! Please train the model first.")
                st.stop()

            with open("models/classifier.pkl", "rb") as f:
                data = pickle.load(f)

            
            if not isinstance(data, dict) or "model" not in data or "columns" not in data:
                st.error("Model file is corrupted or in wrong format. Please retrain the model.")
                st.stop()

            model = data["model"]
            columns = data["columns"]

            missing_cols = [col for col in columns if col not in df.columns]
            if missing_cols:
                st.error(f"Missing columns in uploaded CSV: {missing_cols}")
            else:
                df_input = df[columns]

                predictions = model.predict(df_input)

                df["Prediction"] = predictions
                st.success("Predictions generated successfully! ✅")
                st.dataframe(df)

                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    "Download Predictions CSV",
                    data=csv,
                    file_name="predictions.csv",
                    mime="text/csv"
                )

        except Exception as e:
            st.error(f"Error during prediction: {e}")