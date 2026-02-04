import streamlit as st
from model import predict_grade

st.set_page_config(page_title="Student Grade Predictor", layout="centered")

st.title("🎓 Student Performance Prediction")
st.write("Enter student details to predict the final grade.")

# User inputs
studytime = st.slider("Study Time (1 = low, 4 = high)", 1, 4, 2)
absences = st.slider("Number of Absences", 0, 50, 5)
g1 = st.slider("First Period Grade (G1)", 0, 100, 50)
g2 = st.slider("Second Period Grade (G2)", 0, 100, 50)


# Prepare input
input_data = {
    "studytime": studytime,
    "absences": absences,
    "G1": g1,
    "G2": g2
}

# Predict
if st.button("Predict Final Grade"):
    prediction = predict_grade(input_data)
    st.success(f"📊 Predicted Final Grade: {prediction:.2f}")
