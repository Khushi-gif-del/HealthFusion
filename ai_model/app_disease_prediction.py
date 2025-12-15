import streamlit as st
import numpy as np
import joblib

# Load the trained model and scaler
model = joblib.load("diabetes_model.pkl")
scaler = joblib.load("scaler.pkl")

st.set_page_config(page_title="Diabetes Risk Prediction", layout="centered")

st.title("🤖 Diabetes Risk Prediction")
st.write("This is an educational demo using the Pima Indians Diabetes dataset.")
st.write("It is **not** a medical diagnosis tool.")

st.markdown("---")

# Input fields – match the columns of your dataset (Pima standard)
col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=1)
    glucose = st.number_input("Glucose (mg/dL)", min_value=0, max_value=300, value=120)
    bp = st.number_input("Blood Pressure (mm Hg)", min_value=0, max_value=200, value=70)
    skin = st.number_input("Skin Thickness (mm)", min_value=0, max_value=100, value=20)

with col2:
    insulin = st.number_input("Insulin (IU/mL)", min_value=0, max_value=900, value=80)
    bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=25.0)
    dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5)
    age = st.number_input("Age (years)", min_value=1, max_value=120, value=30)

st.markdown("---")

if st.button("🔍 Predict Risk"):
    # Arrange input into numpy array in the correct order
    input_data = np.array([[pregnancies, glucose, bp, skin, insulin, bmi, dpf, age]])

    # Scale input
    input_scaled = scaler.transform(input_data)

    # Predict class and probability
    prediction = model.predict(input_scaled)[0]
    prob = model.predict_proba(input_scaled)[0][1]  # probability of class 1 (diabetes)

    if prediction == 1:
        st.error(f"⚠️ High risk of diabetes. Estimated probability: **{prob:.2f}**")
    else:
        st.success(f"✅ Low risk of diabetes. Estimated probability: **{prob:.2f}**")

    # Probability bar
    st.markdown("### 📊 Risk Probability")
    st.progress(float(prob))

    st.markdown("---")
    st.markdown("### 🔍 Why this prediction?")

    st.write(
    "This model uses statistical patterns from your health parameters to estimate diabetes risk."
    )

    # Load feature importance
    import pandas as pd
    importance = pd.read_csv("feature_importance.csv")

    st.markdown("#### Top Influencing Factors")
    st.table(importance.head(4))


    # Simple model insight
    st.markdown("----")
    st.markdown("### ℹ️ Note")
    st.write("This prediction is based purely on statistical patterns in the dataset and should not be used as medical advice.")
