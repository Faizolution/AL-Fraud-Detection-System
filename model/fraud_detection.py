# third
import streamlit as st
import pandas as pd
import joblib


# PAGE CONFIG
st.set_page_config(
    page_title="AI Fraud Detection System",
    page_icon="🛡️",
    layout="wide"
)

# LOAD MODEL

model = joblib.load("model/fraud_detection_pipeline.pkl")

# CUSTOM CSS
st.markdown("""
<style>

.stApp{
    background: #000000;
}
            
.main-title{
    font-size:42px;
    font-weight:700;
    color:white;
}

.sub-title{
    color:#9ca3af;
    font-size:18px;
}

.card{
    background:linear-gradient(145deg,#1B263B,#111827);
    border:1px solid #2E3A4F;
    border-radius:15px;
    padding:20px;
    text-align:center;
    box-shadow:0px 5px 20px rgba(0,0,0,0.35);
}

.card h3{
    color:#60A5FA;
    margin-bottom:8px;
}

.card h4{
    color:white;
}

.result-safe{
    background:#0F5132;
    color:white;
    padding:20px;
    border-radius:12px;
    border-left:8px solid #22C55E;
}

.result-danger{
    background:#5B1E1E;
    color:white;
    padding:20px;
    border-radius:12px;
    border-left:8px solid red;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# HEADER

st.markdown("""
<div style="
background: linear-gradient(135deg,#0F172A,#1E3A8A);
padding:35px;
border-radius:18px;
border:1px solid #334155;
box-shadow:0px 8px 25px rgba(0,0,0,0.35);
">

<h1 style="
color:white;
margin-bottom:8px;
font-size:42px;
font-weight:700;
">
🛡️ AI-Powered Financial Fraud Detection System
</h1>

<p style="
color:#CBD5E1;
font-size:18px;
margin-bottom:25px;
">
Identify suspicious financial transactions in real time using a Machine Learning pipeline trained on historical transaction data.
</p>

<div style="display:flex;gap:35px;flex-wrap:wrap;">

  <div style="flex:1; background:#1E293B; padding:20px; border-radius:12px;">
    <h4 style="color:#60A5FA;margin-bottom:5px;">🤖 Machine Learning</h4>
    <p style="color:white;">Pipeline Model</p>
  </div>

  <div style="flex:1; background:#1E293B; padding:20px; border-radius:12px;">
    <h4 style="color:#34D399;margin-bottom:5px;">⚡ Prediction</h4>
    <p style="color:white;">Real-Time Analysis</p>
  </div>

  <div style="flex:1; background:#1E293B; padding:20px; border-radius:12px;">
    <h4 style="color:#FACC15;margin-bottom:5px;">🔒 Security</h4>
    <p style="color:white;">Fraud Risk Assessment</p>
  </div>

</div>

</div>
""", unsafe_allow_html=True)

st.write("")



# --------------------------------------------------------
# DASHBOARD CARDS
# --------------------------------------------------------

c1,c2,c3=st.columns(3)

with c1:

    st.markdown("""
    <div class="card">
        <h3>🤖 Model</h3>
        <h4>Random Forest</h4>
    </div>
    """,unsafe_allow_html=True)

with c2:

    st.markdown("""
    <div class="card">
        <h3>💳 Application</h3>
        <h4>Fraud Detection</h4>
    </div>
    """,unsafe_allow_html=True)

with c3:

    st.markdown("""
    <div class="card">
        <h3>🟢 Status</h3>
        <h4>System Ready</h4>
    </div>
    """,unsafe_allow_html=True)

st.write("")

# --------------------------------------------------------
# INPUT SECTION
# --------------------------------------------------------

st.subheader("Transaction Details")

left,right=st.columns(2)

with left:

    transaction_type = st.selectbox(
    "Transaction Type",
    [
        "CASH_IN",
        "CASH_OUT",
        "DEBIT",
        "PAYMENT",
        "TRANSFER"
    ]
)

    amount=st.number_input(
        "Transaction Amount",
        min_value=0.0,
        value=10000.0
    )

    oldbalanceOrg=st.number_input(
        "Old Balance (Sender)",
        min_value=0.0,
        value=10000.0
    )

with right:

    newbalanceOrg=st.number_input(
        "New Balance (Sender)",
        min_value=0.0,
        value=90000.0
    )

    oldbalanceDest=st.number_input(
        "Old Balance (Receiver)",
        min_value=0.0,
        value=0.0
    )

    newbalanceDest=st.number_input(
        "New Balance (Receiver)",
        min_value=0.0,
        value=0.0
    )

st.write("")

# --------------------------------------------------------
# BUTTON
# --------------------------------------------------------

if st.button("🔍 Predict Transaction",use_container_width=True):

    input_data=pd.DataFrame([{

        "type":transaction_type,
        "amount":amount,
        "oldbalanceOrg":oldbalanceOrg,
        "newbalanceOrig":newbalanceOrg,
        "oldbalanceDest":oldbalanceDest,
        "newbalanceDest":newbalanceDest

    }])

    prediction=model.predict(input_data)[0]

    st.divider()
    st.subheader("Prediction Result")
    if hasattr(model,"predict_proba"):
        probability=model.predict_proba(input_data)[0][1]*100

    else:
        probability=0
    if prediction==1:

        st.markdown(f"""
<div class="result-danger">

# 🚨 Fraudulent Transaction Detected

### Fraud Probability

**{probability:.2f}%**

### Recommendation

• Stop transaction immediately.
• Verify sender identity.
• Perform manual investigation.
• Notify fraud monitoring team.

</div>
""",unsafe_allow_html=True)
        st.progress(min(probability/100,1.0))
    else:
        st.markdown(f"""
<div class="result-safe">

# ✅ Legitimate Transaction

### Fraud Probability

**{probability:.2f}%**

### Recommendation

• Transaction appears legitimate.
• Continue standard verification.
• Store transaction logs.

</div>
""",unsafe_allow_html=True)

        st.progress(min(probability/100,1.0))

# --------------------------------------------------------
# FOOTER
# --------------------------------------------------------
# --------------------------------------------------------
# FRAUD PREVENTION TIPS
# --------------------------------------------------------

st.divider()
st.subheader("🛡️ Fraud Prevention Tips")
col1, col2 = st.columns(2)
with col1:
    st.info("""
### 🔐 Protect Your Account

- Never share your OTP or PIN.
- Use strong and unique passwords.
- Enable Two-Factor Authentication (2FA).
- Monitor your bank statements regularly.
- Only use trusted payment platforms.
""")

with col2:
    st.warning("""
### 🚨 Common Signs of Fraud

- Unexpected requests for money.
- Large transactions you didn't initiate.
- Suspicious login alerts.
- Unknown beneficiaries added.
- Pressure to act immediately.
""")
# --------------------------------------------------------
# WHAT TO DO IF FRAUD OCCURS
# --------------------------------------------------------

st.subheader("📌 What Should You Do If Fraud Happens?")

st.error("""
If you suspect fraudulent activity:

1️⃣ Immediately contact your bank.
         
2️⃣ Block your debit/credit card.
         
3️⃣ Change your banking passwords.
         
4️⃣ Report the transaction through your banking app.
         
5️⃣ File a complaint with the Cyber Crime Portal or local authorities.

⏱️ The faster you report, the higher the chance of recovering your money.
""")
# --------------------------------------------------------
# FOOTER
# --------------------------------------------------------

st.divider()
st.markdown("""
<div style="
padding:20px;
border-radius:12px;
background:#111827;
border:1px solid #374151;
text-align:center;
">

<h4 style="color:#60A5FA;">
🛡️ AI Powered Financial Fraud Detection System
</h4>

<p style="color:#D1D5DB;">
Developed as an Internship Project using Machine Learning and Streamlit
</p>

<p style="color:#9CA3AF;font-size:14px;">
Python • Scikit-Learn • Pandas • Streamlit
</p>

<p style="color:#6B7280;font-size:13px;">
⚠️ Disclaimer: This prediction is generated by a Machine Learning model and should support—not replace—professional fraud investigation and human decision-making.
</p>

</div>
""", unsafe_allow_html=True)


# ⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️
# ⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️
# ⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️

