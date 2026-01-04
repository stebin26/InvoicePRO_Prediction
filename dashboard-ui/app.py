import streamlit as st

st.set_page_config(
    page_title="InvoicePro Dashboard",
    layout="wide"
)

# Header

st.markdown("## 📊 InvoicePro – B2B Billing Intelligence")

st.markdown(
    """
InvoicePro is a **machine-learning powered billing intelligence platform**
designed to help businesses **predict late payments** and **assess client risk**
before invoices become overdue.
"""
)

st.markdown("---")

# What this app does
st.subheader(" What You Can Do Here")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ** Predict Payment Risk**
    - Enter invoice and client details  
    - Get real-time ML predictions  
    - Identify risky payments early
    """)

with col2:
    st.markdown("""
    **📈 Understand Client Risk**
    - Classify clients as Low / Medium / High risk  
    - Support credit & collections decisions  
    - Reduce delayed payments
    """)

st.markdown("---")

# Navigation guidance
st.subheader(" How to Navigate")

st.markdown("""
Use the **sidebar menu** to explore the platform:

- **Home** → Business overview & system status  
- **Payments Risk** → ML-based prediction & risk scoring  
- **Analytics** → High-level risk distribution insights  
""")

st.markdown("---")

# Tech credibility
st.subheader(" Built With")

st.markdown("""
- **FastAPI microservices**
- **Scikit-learn machine learning**
- **Streamlit dashboard**
- **Dockerized architecture**
""")

st.info("This application demonstrates a production-style ML microservices workflow.")
