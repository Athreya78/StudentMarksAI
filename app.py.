import streamlit as st
import joblib

model = joblib.load("model.pkl")

st.title("AI Student Marks Prediction System")

attendance = st.number_input("Attendance")
internal = st.number_input("Internal Marks")
study = st.number_input("Study Hours")
assignment = st.number_input("Assignments Completed")

if st.button("Predict"):
    prediction = model.predict([[attendance,internal,study,assignment]])
    marks = prediction[0]

    st.success(f"Predicted Marks: {marks:.2f}")

    if marks >= 90:
        grade="A+"
    elif marks >=80:
        grade="A"
    elif marks >=70:
        grade="B"
    elif marks >=60:
        grade="C"
    else:
        grade="Fail"

    st.write("Grade:",grade)
