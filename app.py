import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("dataset.csv")

# Prepare training data
X = data[["Attendance", "InternalMarks", "StudyHours", "AssignmentsCompleted"]]
y = data["FinalMarks"]

# Train the model
model = LinearRegression()
model.fit(X, y)

# Streamlit UI
st.title("🎓 AI Student Marks Prediction System")

attendance = st.number_input("Attendance (%)", min_value=0, max_value=100)
internal = st.number_input("Internal Marks", min_value=0, max_value=30)
study = st.number_input("Study Hours per Day", min_value=0, max_value=24)
assignment = st.number_input("Assignments Completed", min_value=0, max_value=20)

if st.button("Predict Marks"):
    prediction = model.predict([[attendance, internal, study, assignment]])
    marks = prediction[0]

    st.success(f"Predicted Final Marks: {marks:.2f}")

    if marks >= 90:
        grade = "A+"
        result = "Pass"
    elif marks >= 80:
        grade = "A"
        result = "Pass"
    elif marks >= 70:
        grade = "B"
        result = "Pass"
    elif marks >= 60:
        grade = "C"
        result = "Pass"
    elif marks >= 40:
        grade = "D"
        result = "Pass"
    else:
        grade = "F"
        result = "Fail"

    st.write("### Grade:", grade)
    st.write("### Result:", result)
