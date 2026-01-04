import pandas as pd

clients = pd.read_csv("clients.csv")
invoices = pd.read_csv("invoices.csv")
payments = pd.read_csv("payments.csv")

print("Clients:", clients.shape)
print("Invoices:", invoices.shape)
print("Payments:", payments.shape)

print("\nInvoice late distribution:")
print(invoices["is_late"].value_counts())

print("\nSample invoice rows:")
print(invoices.head())
