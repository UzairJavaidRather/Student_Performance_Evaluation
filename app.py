import streamlit as st
import numpy as np
import joblib
import warnings
warnings.filterwarnings("ignore")

model = joblib.load("best_model.pkl")

st.title("Student Performance Prediction")

study_hours = st.slider("Study Hours per Day", 0.0, 12.0, 2.0)
attendance = st.slider("Attendance Percentage", 0.0, 100.0, 75.0)
mental_health = st.slider("Mental Health Score (1-10)", 1, 10, 5)
sleep_hours = st.slider("Sleep Hours per Night", 0.0, 12.0, 7.0)
part_time_job = st.selectbox("Part-time Job", ["No", "Yes"])

ptj_encoded = 1 if part_time_job == "Yes" else 0

if st.button("Predict Performance"):

   input_data = np.array([[study_hours, attendance, mental_health, sleep_hours, ptj_encoded]])
   prediction = model.predict(input_data)[0]

   prediction = max(0, min(100, prediction))

   st.success(f"Predicted Student Performance Score: {prediction:.2f}")

   if prediction >= 75:
      st.success("Overall assessment: The student is doing good.")
   elif prediction >= 50:
      st.warning("Overall assessment: The student is doing fairly well but needs improvement.")
   else:
      st.error("Overall assessment: The student needs significant improvement.")

   recommendations = []
   if study_hours < 4:
      recommendations.append("Increase focused study time to at least 4 hours per day.")
   if attendance < 75:
      recommendations.append("Improve attendance to at least 75% by attending classes regularly.")
   if mental_health < 6:
      recommendations.append("Give more attention to mental well-being through breaks, support, or counselling.")
   if sleep_hours < 7:
      recommendations.append("Aim for 7 to 9 hours of sleep each night to improve concentration.")

   if recommendations:
      st.subheader("Recommended changes")
      for recommendation in recommendations:
         st.write(f"- {recommendation}")
   else:
      st.info("The current habits are strong. Maintain them consistently and continue reviewing progress.")