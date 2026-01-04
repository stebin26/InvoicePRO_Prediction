from fastapi import FastAPI

app = FastAPI(title="Payment Service")

payments = []

@app.post("/payments")
def add_payment(payment: dict):
    payments.append(payment)
    return {"msg": "Payment added", "payment": payment}

@app.get("/payments")
def get_payments():
    return payments
