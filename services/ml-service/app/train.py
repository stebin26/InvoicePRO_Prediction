import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import joblib
import os

# Paths
DATA_PATH = "/app/data"
MODEL_PATH = "/app/models"

os.makedirs(MODEL_PATH, exist_ok=True)

# Load data
clients = pd.read_csv(f"{DATA_PATH}/clients.csv")
invoices = pd.read_csv(f"{DATA_PATH}/invoices.csv")

# Merge data
df = invoices.merge(clients, on="client_id", how="left")

# Feature engineering
df["invoice_month"] = pd.to_datetime(df["invoice_date"]).dt.month

features = [
    "invoice_amount",
    "due_days",
    "credit_limit",
    "avg_delay_days",
    "invoice_month"
]

X = df[features]
y = df["is_late"]

# Train / Test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ML Pipeline
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000))
])

# Train model
pipeline.fit(X_train, y_train)

# Save model
joblib.dump(pipeline, f"{MODEL_PATH}/payment_delay_model.pkl")

print("✅ Model trained and saved successfully")
