
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("churn_model.pkl")

st.title("Customer Churn Prediction")
st.write("Enter customer details to predict churn.")

gender = st.selectbox("Gender", ["Male", "Female"])
senior = st.selectbox("Senior Citizen", [0, 1])
partner = st.selectbox("Partner", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["Yes", "No"])

tenure = st.number_input("Tenure", 0, 72, 12)

phone = st.selectbox("Phone Service", ["Yes", "No"])
multiple = st.selectbox("Multiple Lines",
                        ["Yes", "No", "No phone service"])

internet = st.selectbox("Internet Service",
                        ["DSL", "Fiber optic", "No"])

security = st.selectbox("Online Security",
                        ["Yes", "No", "No internet service"])

backup = st.selectbox("Online Backup",
                      ["Yes", "No", "No internet service"])

device = st.selectbox("Device Protection",
                      ["Yes", "No", "No internet service"])

support = st.selectbox("Tech Support",
                       ["Yes", "No", "No internet service"])

tv = st.selectbox("Streaming TV",
                  ["Yes", "No", "No internet service"])

movies = st.selectbox("Streaming Movies",
                      ["Yes", "No", "No internet service"])

contract = st.selectbox("Contract",
                         ["Month-to-month", "One year", "Two year"])

paperless = st.selectbox("Paperless Billing", ["Yes", "No"])

payment = st.selectbox("Payment Method", [
    "Electronic check", "Mailed check",
    "Bank transfer (automatic)",
    "Credit card (automatic)"
])

monthly = st.number_input("Monthly Charges", min_value=0.0, value=70.0)
total = st.number_input("Total Charges", min_value=0.0, value=800.0)

if tenure <= 12:
    group = "0-12 Months"
elif tenure <= 36:
    group = "13-36 Months"
else:
    group = "37-72 Months"

if st.button("Predict Churn"):

    data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": device,
        "TechSupport": support,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total,
        "TenureGroup": group
    }])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Customer is likely to Churn!")
    else:
        st.success("Customer is likely to Stay!")
