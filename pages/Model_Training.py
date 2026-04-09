import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

st.title("🤖 Model Training")

uploaded_file = st.file_uploader("Upload Training CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Dataset Preview:")
    st.dataframe(df.head())

    # ✅ Target column selection with warning
    target = st.selectbox(
        "Select Target Column (what you want to predict)",
        df.columns,
        help="Choose the column your model should predict (e.g., 'purchased')"
    )

    # ✅ Show feature columns so user knows what's being used
    feature_cols = [col for col in df.columns if col != target]
    st.info(f"📊 Features used for training: **{', '.join(feature_cols)}**")
    st.info(f"🎯 Target column: **{target}**")

    # ✅ Validate target column
    unique_vals = df[target].nunique()
    if unique_vals > 20:
        st.warning(f"⚠️ Target column '{target}' has {unique_vals} unique values. Are you sure this is correct?")

    X = df.drop(columns=[target])
    y = df[target]

    if st.button("Train Model"):
        try:
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )

            model = RandomForestClassifier(n_estimators=100, random_state=42)
            model.fit(X_train, y_train)

            accuracy = model.score(X_test, y_test)
            st.success(f"✅ Model trained! Accuracy: **{accuracy:.2%}**")

            # ✅ Show feature importance
            importance_df = pd.DataFrame({
                "Feature": feature_cols,
                "Importance": model.feature_importances_
            }).sort_values("Importance", ascending=False)
            st.write("📈 Feature Importance:")
            st.dataframe(importance_df)

            # ✅ Save model
            os.makedirs("models", exist_ok=True)
            with open("models/classifier.pkl", "wb") as f:
                pickle.dump({
                    "model": model,
                    "columns": X_train.columns.tolist()
                }, f)

            st.success("💾 Model saved successfully!")

        except Exception as e:
            st.error(f"Error during training: {e}")