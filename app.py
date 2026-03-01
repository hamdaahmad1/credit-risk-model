# =====================================
# Credit Scoring Web App
# German Credit Dataset
# =====================================

import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("credit_model.pkl")

st.set_page_config(page_title="Credit Risk Predictor", layout="centered")

st.title("💳 German Credit Risk Prediction")
st.write("Enter the applicant's financial information to predict credit risk.")
st.markdown("---")

# =====================================
# USER INPUTS (NUMERIC BASED ON DATASET)
# =====================================

checking_account_status = st.selectbox(
    "Checking Account Status",
    [1,2,3,4],
    help="1: no account, 2: <0 DM, 3: 0-200 DM, 4: >=200 DM"
)

duration_months = st.number_input(
    "Loan Duration (months)",
    min_value=1,
    value=12
)

credit_history = st.selectbox(
    "Credit History",
    [0,1,2,3,4],
    help="0: delay past, 1: critical, 2: no credits/all paid, 3: credits paid till now, 4: all credits paid"
)

purpose = st.selectbox(
    "Loan Purpose",
    list(range(0,11)),
    help="0: others, 1:new car, 2:used car, 3:furniture, 4:radio/TV, 5:appliances, 6:repairs, 7:education, 8:vacation, 9:retraining, 10:business"
)

credit_amount = st.number_input(
    "Credit Amount",
    min_value=0,
    value=5000
)

savings_account_status = st.selectbox(
    "Savings Account Status",
    [1,2,3,4,5],
    help="1: unknown/no savings, 2:<100, 3:100-500, 4:500-1000, 5:>=1000"
)

employment_duration = st.selectbox(
    "Employment Duration",
    [1,2,3,4,5],
    help="1: unemployed, 2:<1 year, 3:1-4 years, 4:4-7 years, 5:>=7 years"
)

installment_rate_percent = st.selectbox(
    "Installment Rate Category",
    [1,2,3,4],
    help="1: >=35, 2:25-35, 3:20-25, 4:<20"
)

personal_status_sex = st.selectbox(
    "Personal Status / Sex",
    [1,2,3,4],
    help="1: male divorced, 2:female non-single/male single, 3:male married, 4:female single"
)

other_debtors_guarantors = st.selectbox(
    "Other Debtors/Guarantors",
    [1,2,3],
    help="1:none, 2:co-applicant, 3:guarantor"
)

present_residence_years = st.selectbox(
    "Years in Current Residence",
    [1,2,3,4],
    help="1:<1 year, 2:1-4 years, 3:4-7 years, 4:>=7 years"
)

property_status = st.selectbox(
    "Property",
    [1,2,3,4],
    help="1:no property, 2:car/other, 3:life insurance, 4:real estate"
)

age_years = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=30
)

other_installment_plans = st.selectbox(
    "Other Installment Plans",
    [1,2,3],
    help="1:bank, 2:stores, 3:none"
)

housing = st.selectbox(
    "Housing",
    [1,2,3],
    help="1:free, 2:rent, 3:own"
)

number_of_existing_credits = st.selectbox(
    "Existing Credits at Bank",
    [1,2,3,4],
    help="1:1 credit, 2:2-3, 3:4-5, 4:>=6"
)

job = st.selectbox(
    "Job Type",
    [1,2,3,4],
    help="1:unemployed/unskilled non-resident, 2:unskilled resident, 3:skilled employee, 4:manager/self-employed"
)

number_of_dependents = st.selectbox(
    "Number of Dependents",
    [1,2],
    help="1:3 or more, 2:0-2"
)

telephone = st.selectbox(
    "Telephone",
    [1,2],
    help="1:no, 2:yes"
)

foreign_worker = st.selectbox(
    "Foreign Worker",
    [1,2],
    help="1:yes, 2:no"
)

# =====================================
# CREATE INPUT ARRAY
# =====================================

input_data = np.array([[
    checking_account_status,
    duration_months,
    credit_history,
    purpose,
    credit_amount,
    savings_account_status,
    employment_duration,
    installment_rate_percent,
    personal_status_sex,
    other_debtors_guarantors,
    present_residence_years,
    property_status,
    age_years,
    other_installment_plans,
    housing,
    number_of_existing_credits,
    job,
    number_of_dependents,
    telephone,
    foreign_worker
]])

# =====================================
# PREDICTION
# =====================================

if st.button("Predict Credit Risk"):

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.markdown("---")
    st.subheader("Prediction Result")

    st.write(f"Probability of Good Credit: **{probability:.2f}**")

    if prediction == 1:
        st.success("Good Credit Risk ✅")
    else:
        st.error("Bad Credit Risk ❌")

    st.markdown("---")
    st.caption("Model: Random Forest | Dataset: German Credit")