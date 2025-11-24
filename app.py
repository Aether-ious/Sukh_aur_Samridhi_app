
import streamlit as st
import pandas as pd
import requests
import time
import random

# ================= CONFIGURATION =================
# PASTE YOUR AWS API GATEWAY URL HERE (Once you have it)
# Example: "https://xyz.execute-api.us-east-1.amazonaws.com"
API_URL = "https://YOUR_AWS_API_ID.execute-api.us-east-1.amazonaws.com" 

# ================= PAGE SETUP =================
st.set_page_config(page_title="CloudCredit Bank", layout="wide")

# Custom CSS to make it look like a Bank
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { background-color: #00C853; color: white; width: 100%; }
    .metric-card { background-color: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

# ================= SIDEBAR NAVIGATION =================
st.sidebar.title("🏦 CloudCredit Core")
role = st.sidebar.radio("Select Role", ["Customer (Apply)", "Risk Officer (Admin)"])

# ================= ROLE 1: THE CUSTOMER (Apply for Loan) =================
if role == "Customer (Apply)":
    st.title("💸 FastCash Personal Loans")
    st.markdown("Get approved in seconds. AI-powered underwriting.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Your Details")
        name = st.text_input("Full Name", "Aakash Data")
        income = st.number_input("Annual Income ($)", min_value=10000, value=65000)
        credit_score = st.slider("Estimated Credit Score", 300, 850, 720)
        
    with col2:
        st.subheader("Loan Request")
        amount = st.number_input("Loan Amount Needed ($)", min_value=500, value=5000, step=100)
        term = st.selectbox("Term Length", ["12 Months", "24 Months", "36 Months"])
        purpose = st.selectbox("Purpose", ["Debt Consolidation", "Home Improvement", "Business", "Other"])

    st.markdown("---")
    
    # THE "APPLY" BUTTON
    if st.button("Check Eligibility Now"):
        with st.spinner("Connecting to Bureau... Running Fraud Checks..."):
            time.sleep(2) # Simulating network latency
            
            # --------------------------------------
            # LOGIC: Switch between MOCK and REAL here
            # --------------------------------------
            try:
                # REAL MODE (Uncomment when AWS is ready)
                # payload = {"user_id": 1, "amount": amount, "credit_score": credit_score}
                # response = requests.post(f"{API_URL}/apply_loan", json=payload).json()
                
                # MOCK MODE (For your Portfolio Demo today)
                # Simulating the AWS Lambda logic we wrote earlier
                fraud_risk = 0.0
                if amount > 10000 and credit_score < 600:
                    status = "DECLINED"
                    reason = "High Risk (Model V2)"
                    fraud_risk = 0.95
                elif amount > 50000:
                     status = "DECLINED"
                     reason = "Amount exceeds policy"
                else:
                    status = "APPROVED"
                    reason = "Standard Risk"
                    fraud_risk = 0.12
                
                response = {"status": status, "reason": reason, "fraud_score": fraud_risk}

            except:
                st.error("Could not connect to Banking Core.")
                st.stop()

            # DISPLAY RESULTS
            if response['status'] == "APPROVED":
                st.success(f"🎉 CONGRATULATIONS, {name}!")
                st.balloons()
                st.metric(label="Approved Amount", value=f"${amount:,.2f}")
                st.info(f"Interest Rate: 12.5% APR | Monthly Payment: ${(amount/12)*1.12:,.2f}")
            else:
                st.error("❌ Application Declined")
                st.warning(f"Reason: {response['reason']}")

# ================= ROLE 2: THE RISK OFFICER (Analytics Dashboard) =================
else:
    st.title("🛡️ Risk Control Tower")
    st.markdown("Real-time monitoring of credit risk and fraud anomalies.")
    
    # MOCK DATA FOR DASHBOARD
    # In real life, this comes from 'SELECT * FROM risk_logs' in Athena/BigQuery
    data = pd.DataFrame({
        'Application ID': [f'APP-{i}' for i in range(1001, 1021)],
        'Amount': [random.randint(1000, 25000) for _ in range(20)],
        'Credit Score': [random.randint(500, 850) for _ in range(20)],
        'Fraud Probability': [random.random() for _ in range(20)],
        'Status': ['Approved' if random.random() > 0.2 else 'Declined' for _ in range(20)]
    })
    
    # TOP LEVEL METRICS
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Applications (Today)", "1,240", "+12%")
    m2.metric("Fraud Blocked", "$450,000", "3 Cases")
    m3.metric("Avg. Approval Rate", "78%", "-2%")
    
    st.markdown("---")
    
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.subheader("Live Application Feed")
        # Highlight high fraud risk in RED
        def highlight_risk(row):
            val = row.loc['Fraud Probability']
            if val > 0.8: return ['background-color: #ffcccc'] * len(row)
            return [''] * len(row)

        st.dataframe(data.style.apply(highlight_risk, axis=1), use_container_width=True)

    with col_right:
        st.subheader("Risk Distribution")
        st.bar_chart(data.set_index('Application ID')['Fraud Probability'])
        
        st.warning("⚠️ Alert: High volume of applications detected from IP Block 192.168.x.x")