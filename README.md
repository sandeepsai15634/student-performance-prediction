# Linear Regression Prediction Dashboard

## Project Overview

This project is a Machine Learning application developed using Python, Scikit-learn, and Streamlit. The application predicts a student's Math Score based on demographic and academic features. It demonstrates the complete machine learning workflow, from data preprocessing and model training to deployment using Streamlit.

## Objective

The objective of this project is to predict the Math Score of a student using the following input features:

- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch
- Test Preparation Course
- Reading Score
- Writing Score

## Machine Learning Algorithm

- Linear Regression

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

## Project Structure

```
Linear_Regression_Project/
│
├── app.py
├── linear_regression.pkl
├── label_encoders.pkl
├── requirements.txt
├── exams.csv
└── README.md
```

## Dataset

Dataset Name: Students Performance in Exams

Target Variable:

- Math Score

Input Features:

- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch
- Test Preparation Course
- Reading Score
- Writing Score

## Features

- Home Page
- Dataset Explorer
- Dataset Summary
- Math Score Prediction
- Model Information

## Installation

Clone the repository:

```bash
git clone <repository_url>
```

Navigate to the project directory:

```bash
cd Linear_Regression_Project
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Running the Application

Run the following command:

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

## Deployment

This application can be deployed using Streamlit Cloud.

Steps:

1. Upload the project to a GitHub repository.
2. Sign in to Streamlit Cloud.
3. Select the GitHub repository.
4. Choose `app.py` as the main application file.
5. Deploy the application.

## Model Files

- linear_regression.pkl – Trained Linear Regression model.
- label_encoders.pkl – Saved Label Encoders used during preprocessing.

## Future Enhancements

- Interactive data visualizations
- Model performance metrics
- Batch prediction using CSV upload
- Support for multiple regression algorithms
- Improved dashboard design

## License

This project is intended for educational and learning purposes.