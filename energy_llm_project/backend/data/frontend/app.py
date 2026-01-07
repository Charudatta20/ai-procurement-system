import streamlit as st
import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Procurement Dashboard",
    layout="wide"
)

st.title("🧠 AI Procurement & Contract Intelligence System")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Vendor Ranking",
        "RFQ Bid Evaluation",
        "Negotiation Suggestions",
        "Fraud Detection",
        "Predictive Analytics",
    ]
)

# ---------- Common function for CENTER aligned table ----------
def show_centered_table(data):
    df = pd.DataFrame(data)

    styled_df = df.style.set_properties(
        **{"text-align": "center"}
    ).set_table_styles(
        [
            {"selector": "th", "props": [("text-align", "center")]}
        ]
    )

    st.dataframe(styled_df, use_container_width=True)


# ---------------- Vendor Ranking ----------------
if menu == "Vendor Ranking":
    st.header("📊 Vendor Ranking")

    try:
        res = requests.get(f"{BASE_URL}/vendors/rank", timeout=5)
        res.raise_for_status()
        data = res.json()
        show_centered_table(data)

    except Exception as e:
        st.error(f"❌ Backend error: {e}")


# ---------------- RFQ Bid Evaluation ----------------
elif menu == "RFQ Bid Evaluation":
    st.header("📄 RFQ Bid Evaluation")

    try:
        res = requests.get(f"{BASE_URL}/rfq/bids/evaluate", timeout=5)
        res.raise_for_status()
        data = res.json()
        show_centered_table(data)

    except Exception as e:
        st.error(f"❌ Backend error: {e}")


# ---------------- Negotiation Suggestions ----------------
elif menu == "Negotiation Suggestions":
    st.header("🤝 Negotiation AI Suggestions")

    try:
        res = requests.get(f"{BASE_URL}/negotiation/suggestions", timeout=5)
        res.raise_for_status()
        data = res.json()
        show_centered_table(data)

    except Exception as e:
        st.error(f"❌ Backend error: {e}")


# ---------------- Fraud Detection ----------------
elif menu == "Fraud Detection":
    st.header("🚨 Invoice Fraud Detection")

    try:
        res = requests.get(f"{BASE_URL}/fraud/invoices", timeout=5)
        res.raise_for_status()
        data = res.json()
        show_centered_table(data)

    except Exception as e:
        st.error(f"❌ Backend error: {e}")


# ---------------- Predictive Analytics ----------------
elif menu == "Predictive Analytics":
    st.header("📈 Project Risk Prediction")

    try:
        res = requests.get(f"{BASE_URL}/predict/project-risk", timeout=5)
        res.raise_for_status()
        data = res.json()
        show_centered_table(data)

    except Exception as e:
        st.error(f"❌ Backend error: {e}")
