import streamlit as st
import numpy as np
import pickle

# ----------------------------------
# Page Config
# ----------------------------------
st.set_page_config(
    page_title="Internship Selection Prediction",
    page_icon="💼",
    layout="centered"
)

st.title("💼 Internship Selection Prediction")
st.write("Enter the student details to predict internship selection.")

# ----------------------------------
# Load Model and Scaler
# ----------------------------------
@st.cache_resource
def load_artifacts():
    with open("New_RFmodel.pkl", "rb") as f:
        model = pickle.load(f)

    with open("New_scaler.pkl", "rb") as f:
        scaler = pickle.load(f)

    return model, scaler

model, scaler = load_artifacts()

# ----------------------------------
# Input Fields
# ----------------------------------
student_id = st.number_input("Student ID", min_value=1, value=1, step=1)

cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=7.5)

skills_score = st.number_input("Skills Score", min_value=0, max_value=100, value=70)

projects_count = st.number_input("Projects Count", min_value=0, value=2)

internships_done = st.number_input("Internships Done", min_value=0, value=1)

communication_score = st.number_input("Communication Score", min_value=0, max_value=100, value=75)

aptitude_score = st.number_input("Aptitude Score", min_value=0, max_value=100, value=70)

coding_test_score = st.number_input("Coding Test Score", min_value=0, max_value=100, value=75)

resume_score = st.number_input("Resume Score", min_value=0, max_value=100, value=80)

extracurricular = st.selectbox(
    "Extracurricular Activities",
    ["Yes", "No"]
)
extracurricular = 1 if extracurricular == "Yes" else 0

hackathons_participated = st.number_input("Hackathons Participated", min_value=0, value=1)

certifications_count = st.number_input("Certifications Count", min_value=0, value=2)

linkedin_activity_score = st.number_input("LinkedIn Activity Score", min_value=0, max_value=100, value=60)

github_score = st.number_input("GitHub Score", min_value=0, max_value=100, value=65)

soft_skills_score = st.number_input("Soft Skills Score", min_value=0, max_value=100, value=80)

interview_score = st.number_input("Interview Score", min_value=0, max_value=100, value=75)

consistency_score = st.number_input("Consistency Score", min_value=0, max_value=100, value=85)

backlogs = st.number_input("Backlogs", min_value=0, value=0)

placement_training = st.selectbox(
    "Placement Training",
    ["Yes", "No"]
)
placement_training = 1 if placement_training == "Yes" else 0

college_tier = st.selectbox(
    "College Tier",
    ["Tier 1", "Tier 2", "Tier 3"]
)

college_tier = {
    "Tier 1": 1,
    "Tier 2": 2,
    "Tier 3": 3
}[college_tier]

# ----------------------------------
# Prediction
# ----------------------------------
if st.button("Predict Selection"):

    input_data = np.array([[
        student_id,
        cgpa,
        skills_score,
        projects_count,
        internships_done,
        communication_score,
        aptitude_score,
        coding_test_score,
        resume_score,
        extracurricular,
        hackathons_participated,
        certifications_count,
        linkedin_activity_score,
        github_score,
        soft_skills_score,
        interview_score,
        consistency_score,
        backlogs,
        placement_training,
        college_tier
    ]])

    scaled_input = scaler.transform(input_data)

    prediction = model.predict(scaled_input)

    if prediction[0] == 1:
        st.success("🎉 Congratulations! Student is Selected for Internship.")
    else:
        st.error("❌ Student is Not Selected for Internship.")