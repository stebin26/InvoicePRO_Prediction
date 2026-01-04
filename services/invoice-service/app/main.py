from fastapi import FastAPI

app = FastAPI(title="Invoice Service")

invoices = []

@app.post("/invoices")
def create_invoice(invoice: dict):
    invoices.append(invoice)
    return {"msg": "Invoice created", "invoice": invoice}

@app.get("/invoices")
def get_invoices():
    return invoices
