# Internship Selection Prediction Using Machine Learning

## Project Description

This project focuses on predicting student internship selection using Machine Learning techniques. A Random Forest Classifier is used to predict whether a student will be selected for an internship based on academic performance, technical skills, projects, communication skills, and interview scores.

The project uses a trained machine learning model and StandardScaler to preprocess input data before making predictions. A Streamlit web application provides a user-friendly interface to enter student details and predict internship selection.

## Technologies Used

- Python
- Machine Learning
- Random Forest Classifier
- Scikit-learn
- NumPy
- Streamlit
- Pickle

## Project Files

- `App.py` – Streamlit application for entering student details and predicting internship selection.
- `New_RFmodel.pkl` – Trained Random Forest Classification Model.
- `New_scaler.pkl` – StandardScaler used for feature scaling.
- `requirements.txt` – Required Python libraries.
- `README.md` – Project documentation.

## Input Features

The model uses 20 input features:

1. Student ID
2. CGPA
3. Skills Score
4. Projects Count
5. Internships Done
6. Communication Score
7. Aptitude Score
8. Coding Test Score
9. Resume Score
10. Extracurricular Activities
11. Hackathons Participated
12. Certifications Count
13. LinkedIn Activity Score
14. GitHub Score
15. Soft Skills Score
16. Interview Score
17. Consistency Score
18. Backlogs
19. Placement Training
20. College Tier

## Machine Learning Algorithm

Random Forest Classifier is used to predict internship selection.

StandardScaler is applied to scale the input features before passing them to the trained model.

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the Streamlit application:

```bash
streamlit run App.py
```

## Prediction

The application predicts whether a student is selected or not selected for an internship based on the entered details.

- Selected: Displays a congratulations message.
- Not Selected: Displays a not selected message.

## Conclusion

This project demonstrates how Machine Learning can be used to predict internship selection based on student academic performance, technical skills, and other important factors.
