# 💳 Credit Risk Prediction Web App

This project is a **Machine Learning Credit Scoring System** that predicts whether a loan applicant is a **good or bad credit risk** based on their financial and personal information.

The model is trained using the **German Credit Dataset** and deployed as an interactive web application using **Streamlit**.

---

## 📊 Project Objective

Banks and financial institutions need to evaluate whether a customer is likely to **repay a loan or default**.

The goal of this project is to build a **credit scoring model** that:

- Predicts credit risk of loan applicants
- Uses historical financial data
- Provides probability of good/bad credit
- Allows users to test predictions through a web interface

---

## 📁 Dataset

Dataset used: **German Credit Dataset**

The dataset contains information about **1000 loan applicants** and **20 features**, including:

- Checking account status
- Loan duration
- Credit history
- Loan purpose
- Credit amount
- Savings account status
- Employment duration
- Installment rate
- Housing status
- Job type
- Age
- Number of dependents
- Foreign worker status

### Target Variable

| Value | Meaning |
|------|------|
| 0 | Bad Credit Risk |
| 1 | Good Credit Risk |

---

## 🤖 Machine Learning Model

Model used:

**Random Forest Classifier**

Random Forest works well for credit scoring because it:

- Handles both categorical and numerical data
- Reduces overfitting
- Provides strong predictive performance

---

## ⚙️ Technologies Used

- Python
- Scikit-learn
- Pandas
- NumPy
- Streamlit

---

## 🌐 Web Application

The trained model is deployed using **Streamlit**, allowing users to:

1. Enter customer financial information
2. Click **Predict Credit Risk**
3. Receive a prediction instantly

Output includes:

- Credit risk prediction (Good / Bad)
- Probability score


TO TEST THE MODEL YOU CAN USE THE LINK BELOW:
https://credit-risk-model-kymp7jgum3xtyucgehmrqd.streamlit.app/

