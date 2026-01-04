from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(title="ML Service – Payment Delay & Client Risk")

MODEL_PATH = "models/payment_delay_model.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)

# Request schema
class PaymentDelayRequest(BaseModel):
    invoice_amount: float
    due_days: int
    credit_limit: float
    avg_delay_days: float
    invoice_month: int

# Risk scoring logic
def get_client_risk(probability: float) -> str:
    if probability >= 0.7:
        return "High Risk"
    elif probability >= 0.4:
        return "Medium Risk"
    else:
        return "Low Risk"

# Prediction endpoint
@app.post("/predict/payment-delay")
def predict_payment_delay(data: PaymentDelayRequest):

    df = pd.DataFrame([{
        "invoice_amount": data.invoice_amount,
        "due_days": data.due_days,
        "credit_limit": data.credit_limit,
        "avg_delay_days": data.avg_delay_days,
        "invoice_month": data.invoice_month
    }])

    late_probability = model.predict_proba(df)[0][1]
    prediction = "Late" if late_probability >= 0.5 else "On-Time"
    risk = get_client_risk(late_probability)

    return {
        "late_probability": round(late_probability, 3),
        "prediction": prediction,
        "client_risk": risk
    }
