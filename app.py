import streamlit as st
import pandas as pd
import joblib

# Page Configuration
st.set_page_config(page_title="Linear Regression Dashboard", layout="wide")

# Load Files
model = joblib.load("linear_regression.pkl")
label_encoders = joblib.load("label_encoders.pkl")
df = pd.read_csv("exams.csv")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Dataset", "Prediction", "About"])

# Home Page
if page == "Home":

    st.title("Linear Regression Prediction Dashboard")

    st.write(
        """
        This application predicts the **Math Score**
        using a trained Linear Regression model.
        """
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Target", "Math Score")

# Dataset Page
elif page == "Dataset":

    st.title("Dataset")

    st.subheader("First Five Records")
    st.dataframe(df.head())

    st.subheader("Dataset Shape")
    st.write(df.shape)

    st.subheader("Statistical Summary")
    st.dataframe(df.describe())

# Prediction Page
elif page == "Prediction":

    st.title("Predict Math Score")

    gender = st.selectbox("Gender", label_encoders["gender"].classes_)
    race = st.selectbox("Race/Ethnicity", label_encoders["race/ethnicity"].classes_)
    education = st.selectbox(
        "Parental Education",
        label_encoders["parental level of education"].classes_
    )
    lunch = st.selectbox("Lunch", label_encoders["lunch"].classes_)
    test = st.selectbox(
        "Test Preparation",
        label_encoders["test preparation course"].classes_
    )

    reading = st.number_input("Reading Score", min_value=0, max_value=100, value=50)
    writing = st.number_input("Writing Score", min_value=0, max_value=100, value=50)

    if st.button("Predict"):

        input_data = pd.DataFrame({
            "gender": [label_encoders["gender"].transform([gender])[0]],
            "race/ethnicity": [label_encoders["race/ethnicity"].transform([race])[0]],
            "parental level of education": [
                label_encoders["parental level of education"].transform([education])[0]
            ],
            "lunch": [label_encoders["lunch"].transform([lunch])[0]],
            "test preparation course": [
                label_encoders["test preparation course"].transform([test])[0]
            ],
            "reading score": [reading],
            "writing score": [writing]
        })

        prediction = model.predict(input_data)

        predicted_score = float(prediction.ravel()[0])

        st.success(f"Predicted Math Score: {predicted_score:.2f}")

# About Page
else:

    st.title("About")

    st.write("""
    **Algorithm:** Linear Regression

    **Target Variable:** Math Score

    **Input Features**
    - Gender
    - Race/Ethnicity
    - Parental Level of Education
    - Lunch
    - Test Preparation Course
    - Reading Score
    - Writing Score

    This application demonstrates a Linear Regression model
    built using Scikit-learn and deployed using Streamlit.
    """)