import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("water_model.pkl")
columns = joblib.load("columns.pkl")

st.set_page_config(page_title="Water Potability Predictor", layout="centered")

st.title("💧 Water Potability Prediction App")

st.markdown("Enter water quality parameters to check if water is safe to drink.")

# Input fields
ph = st.number_input("pH", value=7.0)
Hardness = st.number_input("Hardness", value=150.0)
Solids = st.number_input("Solids", value=10000.0)
Chloramines = st.number_input("Chloramines", value=7.0)
Sulfate = st.number_input("Sulfate", value=300.0)
Conductivity = st.number_input("Conductivity", value=400.0)
Organic_carbon = st.number_input("Organic Carbon", value=10.0)
Trihalomethanes = st.number_input("Trihalomethanes", value=60.0)
Turbidity = st.number_input("Turbidity", value=3.0)

# Prediction button
if st.button("Predict"):
    input_data = np.array([[ph, Hardness, Solids, Chloramines,
                            Sulfate, Conductivity, Organic_carbon,
                            Trihalomethanes, Turbidity]])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("✅ Water is Potable (Safe to Drink)")
    else:
        st.error("❌ Water is NOT Potable (Unsafe)")
