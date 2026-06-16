# Customer Churn Prediction Web Application

## Project Overview

Customer churn is one of the most important business challenges for subscription-based companies such as telecom providers, SaaS businesses, streaming platforms, and financial services.

Acquiring a new customer is often significantly more expensive than retaining an existing one. Therefore, identifying customers who are likely to churn enables organizations to take proactive retention actions.

This project builds a machine learning-powered web application that predicts customer churn probability and provides business recommendations for customer retention.

The application is built using:

- Logistic Regression
- Scikit-Learn
- Streamlit
- Python

and is deployed as an interactive web application.

---

## Business Problem

Telecom companies lose customers every month due to:

- High pricing
- Better competitor offers
- Poor customer support
- Contract expirations
- Lack of engagement

The objective is to predict:

> Will this customer churn?

before they actually leave.

This allows businesses to:

- Reduce churn
- Improve customer retention
- Increase customer lifetime value
- Optimize marketing spend

---

## Live Demo

### Streamlit Application

[Live Demo]https://churnwebapp-2djmyep3akodirxkop5uvd.streamlit.app/

---

## Dataset

### Telco Customer Churn Dataset

Dataset Source:

https://www.kaggle.com/datasets/blastchar/telco-customer-churn

### Dataset Summary

| Metric | Value |
|----------|----------:|
| Total Customers | 7,043 |
| Features | 21 |
| Churned Customers | 1,869 |
| Retained Customers | 5,174 |

### Target Variable

```text
Churn
```

- Yes = Customer Left
- No = Customer Retained

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- Streamlit
- Git
- GitHub

---

# Project Workflow

Data Collection

↓

Data Cleaning

↓

Exploratory Data Analysis

↓

Feature Engineering

↓

One-Hot Encoding

↓

Train-Test Split

↓

Logistic Regression Model

↓

Model Evaluation

↓

Model Serialization

↓

Streamlit Web App

↓

Deployment

---

# Exploratory Data Analysis

## Overall Churn Rate

| Churn Status | Percentage |
|-------------|------------:|
| No | 73.46% |
| Yes | 26.54% |

### Insight

Approximately 1 in 4 customers leave the company.

---

## Churn by Contract Type

| Contract | Churn Rate |
|-----------|-----------:|
| Month-to-Month | 42.71% |
| One Year | 11.28% |
| Two Year | 2.85% |

### Insight

Customers with long-term contracts are significantly less likely to churn.

---

## Churn by Internet Service

| Internet Service | Churn Rate |
|------------------|-----------:|
| Fiber Optic | 41.89% |
| DSL | 19.00% |
| No Internet | 7.43% |

### Insight

Fiber optic customers exhibited the highest churn rate.

---

## Churn by Payment Method

| Payment Method | Churn Rate |
|---------------|-----------:|
| Electronic Check | 45.29% |
| Mailed Check | 19.20% |
| Bank Transfer | 16.73% |
| Credit Card | 15.25% |

### Insight

Customers paying through electronic checks are more likely to churn.

---

# Machine Learning Model

## Logistic Regression

Logistic Regression was selected as the final model because it delivered the best overall balance between:

- Accuracy
- Interpretability
- Business Explainability

---

# Model Performance

## Accuracy

```text
80.31%
```

## ROC-AUC Score

```text
0.8365
```

## Confusion Matrix

```text
[[915 118]
 [159 215]]
```

## Classification Report

| Metric | Churn |
|----------|----------:|
| Precision | 0.65 |
| Recall | 0.57 |
| F1 Score | 0.61 |

---

# Key Churn Drivers

## Features Increasing Churn Risk

| Feature | Coefficient |
|----------|----------:|
| InternetService_Fiber optic | 0.684 |
| PaymentMethod_Electronic check | 0.390 |
| PaperlessBilling_Yes | 0.298 |
| MultipleLines_Yes | 0.279 |
| StreamingTV_Yes | 0.205 |

### Business Interpretation

Customers with:

- Fiber optic service
- Electronic check payments
- Paperless billing

show higher churn tendencies.

---

## Features Reducing Churn Risk

| Feature | Coefficient |
|----------|----------:|
| Contract_Two year | -1.367 |
| Contract_One year | -0.749 |
| OnlineSecurity_Yes | -0.460 |
| TechSupport_Yes | -0.421 |
| Dependents_Yes | -0.229 |

### Business Interpretation

Long-term contracts and additional support services significantly improve customer retention.

---

# Web Application Features

Users can input:

- Customer Tenure
- Monthly Charges
- Contract Type
- Internet Service Type
- Paperless Billing Preference

The application returns:

- Churn Probability
- Risk Category
- Business Recommendations

---

## Risk Levels

### Low Risk

```text
Churn Probability < 40%
```

Recommended Action:

- Continue engagement

---

### Medium Risk

```text
40% - 70%
```

Recommended Action:

- Personalized offers
- Loyalty campaigns

---

### High Risk

```text
> 70%
```

Recommended Action:

- Retention discount
- Customer success outreach
- Special offers

---

# Application Screenshots

## Home Page

![Home Page](assets/home_page.png)

---

## Prediction Result

![Prediction Result](assets/prediction_result.png)

---

# Real-World Applications

This solution can be used by:

### Telecom

- Airtel
- Jio
- Vodafone Idea

### SaaS Platforms

- Salesforce
- HubSpot

### Subscription Businesses

- Netflix
- Spotify
- Amazon Prime

### Banking & Financial Services

- Credit card retention
- Customer loyalty programs

---

# Future Improvements

Potential enhancements:

- Random Forest & XGBoost Models
- Hyperparameter Tuning
- Customer Segmentation Integration
- Explainable AI (SHAP)
- Real-Time Prediction API
- Docker Deployment
- AWS / Azure Hosting

---

# Project Structure

```text
PJ_10_Churn_WebApp/

│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── notebooks/
│   └── churn_prediction.ipynb
├   |── model.pkl
├   |── feature_columns.pkl
│
└── assets/
    ├── home_page.png
    └── prediction_result.png
```

---

# Skills Demonstrated

- Exploratory Data Analysis
- Feature Engineering
- Classification Modeling
- Logistic Regression
- Model Serialization
- Joblib
- Streamlit Development
- Deployment
- Business Analytics
- Customer Retention Modeling

---

# Author

**Aditya Hande**

Machine Learning & Data Science Portfolio Project
