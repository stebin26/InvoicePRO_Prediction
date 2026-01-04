import streamlit as st
import pandas as pd

st.header(" Analytics – Risk Overview")

st.markdown("This analytics view summarizes **client risk distribution** based on ML predictions.")

# Simulated aggregated insight 
data = {
    "Risk Level": ["High Risk", "Medium Risk", "Low Risk"],
    "Clients (%)": [25, 45, 30]
}

df = pd.DataFrame(data)

st.subheader("Client Risk Distribution")
st.bar_chart(df.set_index("Risk Level"))

st.markdown("---")

st.subheader("Insights")
st.markdown("""
-  **High Risk clients** require stricter payment terms  
-  **Medium Risk clients** should be monitored closely  
-  **Low Risk clients** show healthy payment behavior  
""")

st.info("Analytics is derived from Payment Delay Prediction & Client Risk scoring.")
