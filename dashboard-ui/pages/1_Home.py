import streamlit as st

st.header("📊 InvoicePro – B2B Billing Intelligence")

st.markdown(
    "InvoicePro helps businesses **predict payment delays** and **assess client risk** "
    "using machine learning and microservices."
)

st.markdown("---")

# System Status
st.subheader("🟢 System Status")

col1, col2, col3 = st.columns(3)

col1.success("ML Service: Online")
col2.success("Invoice Service: Online")
col3.success("Risk Engine: Active")

st.markdown("---")

# Business KPIs
st.subheader("📈 Key Business Indicators")

k1, k2, k3 = st.columns(3)

k1.metric("Invoices Analyzed", "50,000+")
k2.metric("High-Risk Clients", "24%")
k3.metric("ML Prediction Accuracy", "~78%")

st.markdown("---")

# ML Capabilities
st.subheader("🤖 Machine Learning Capabilities")

st.markdown("""
- **Payment Delay Prediction**  
  Predicts whether an invoice is likely to be paid late.

- **Client Risk Scoring**  
  Classifies clients as Low, Medium, or High risk based on payment behavior.
""")

st.markdown("---")

# How to Use
st.subheader("🧭 How to Use This Dashboard")

st.markdown("""
1. Go to **Payments Risk** to predict invoice payment behavior.  
2. Enter invoice and client details.  
3. Get **real-time ML predictions and risk classification**.  
4. Use **Analytics** to understand overall risk trends.
""")

st.markdown("---")

# Tech Stack
st.subheader("🛠️ Technology Stack")

st.markdown("""
- **Backend**: FastAPI microservices  
- **ML**: Scikit-learn (Logistic Regression)  
- **UI**: Streamlit  
- **Containerization**: Docker & Docker Compose  
- **Deployment-ready**: Kubernetes
""")

st.info("This is a demo system built with production-style architecture.")
