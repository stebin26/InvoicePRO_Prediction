import streamlit as st
import requests

st.header("💳 Payment Delay & Client Risk")

invoice_amount = st.number_input("Invoice Amount", min_value=1000, value=50000)
due_days = st.selectbox("Payment Terms (days)", [15, 30, 45])
credit_limit = st.number_input("Client Credit Limit", min_value=10000, value=200000)
avg_delay_days = st.number_input("Client Avg Delay Days", min_value=0, value=10)
invoice_month = st.selectbox("Invoice Month", list(range(1, 13)))

if st.button("Predict Payment Risk"):
    payload = {
        "invoice_amount": invoice_amount,
        "due_days": due_days,
        "credit_limit": credit_limit,
        "avg_delay_days": avg_delay_days,
        "invoice_month": invoice_month
    }

    response = requests.post(
        "http://ml-service:8000/predict/payment-delay",
        json=payload
    )

    if response.status_code == 200:
        result = response.json()

        st.metric("Late Probability", result["late_probability"])
        st.metric("Prediction", result["prediction"])

        risk = result["client_risk"]
        if risk == "High Risk":
            st.error(f"Client Risk: {risk}")
        elif risk == "Medium Risk":
            st.warning(f"Client Risk: {risk}")
        else:
            st.success(f"Client Risk: {risk}")
    else:
        st.error("Invalid input sent to ML service")
