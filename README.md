# Iris Flower Prediction API 🌸

A Machine Learning-based REST API built using **Python, Scikit-learn, and FastAPI** to predict Iris flower species based on flower measurements.

## 📌 Project Overview

This project demonstrates the deployment of a Machine Learning model through a FastAPI application.

The model uses Logistic Regression to classify Iris flowers into three species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

## 🎯 Objectives

- Build a Machine Learning classification model.
- Train and evaluate the model using the Iris dataset.
- Save the trained model using Joblib.
- Develop REST API endpoints using FastAPI.
- Provide predictions through API requests.

## 🛠️ Technologies Used

- Python
- FastAPI
- Scikit-learn
- NumPy
- Pandas
- Joblib
- Uvicorn
- Swagger UI

## 📂 Project Structure

```text
ml_model_deploy/
│
├── main.py
├── trained_model.py
├── iris_model.joblib
├── requirements.txt
├── .gitignore
└── README.md
```

## 🤖 Machine Learning Model

- Dataset: Iris Dataset
- Algorithm: Logistic Regression
- Feature Scaling: StandardScaler
- Model Pipeline: Scikit-learn Pipeline
- Train-Test Split: 80:20
- Random State: 42

**Model Accuracy:** 100% on the test split used in this project.

The trained model and target class names are saved using Joblib.

## 🚀 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home endpoint |
| POST | `/predict` | Predict Iris flower species |

## 📖 API Documentation

FastAPI provides interactive API documentation using Swagger UI.

Run the application and visit:

```text
http://127.0.0.1:8000/docs
```

Use the Swagger interface to test the prediction endpoint.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ramyadubakula03/iris-flower-prediction-api.git
```

### 2. Navigate to the project directory

```bash
cd iris-flower-prediction-api
```

### 3. Create a virtual environment

```bash
python -m venv myenv
```

### 4. Activate the virtual environment

For Linux / WSL:

```bash
source myenv/bin/activate
```

For Windows:

```bash
myenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the FastAPI application

```bash
uvicorn main:app --reload
```

### 7. Access the API

```text
http://127.0.0.1:8000/docs
```

## 📊 Expected Outcome

The API accepts Iris flower measurements and returns a predicted flower species based on the trained Machine Learning model.

## 👩‍💻 Author

**Dubakula Ramya**

GitHub: [ramyadubakula03](https://github.com/ramyadubakula03)

---

⭐ If you find this project useful, consider giving it a star!
