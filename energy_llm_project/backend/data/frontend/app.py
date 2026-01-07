import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "http://127.0.0.1:8000"

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="AI Procurement Dashboard",
    layout="wide"
)

st.title("AI Procurement & Contract Intelligence System")

# ---------------- Sidebar ----------------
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

# ---------------- Risk Color Helper ----------------
def color_risk(val):
    if val == "High":
        return "color: red; font-weight: bold"
    elif val == "Medium":
        return "color: orange; font-weight: bold"
    elif val == "Low":
        return "color: green; font-weight: bold"
    return ""

# ---------------- Table Renderer ----------------
def show_centered_table(data):
    df = pd.DataFrame(data)

    risk_cols = []
    for col in ["cost_risk", "delay_risk", "risk_flag"]:
        if col in df.columns:
            risk_cols.append(col)

    styled_df = (
        df.style
        .applymap(color_risk, subset=risk_cols if risk_cols else None)
        .set_properties(**{"text-align": "center"})
        .set_table_styles(
            [{"selector": "th", "props": [("text-align", "center")]}]
        )
    )

    st.dataframe(styled_df, use_container_width=True)

# ---------------- Charts (Predictive Analytics) ----------------
def plot_risk_distribution(data):
    df = pd.DataFrame(data)

    counts = {
        "High": len(df[(df["cost_risk"] == "High") | (df["delay_risk"] == "High")]),
        "Medium": len(df[(df["cost_risk"] == "Medium") | (df["delay_risk"] == "Medium")]),
        "Low": len(df[(df["cost_risk"] == "Low") & (df["delay_risk"] == "Low")]),
    }

    fig, ax = plt.subplots()
    ax.bar(counts.keys(), counts.values())
    ax.set_title("Project Risk Distribution")
    ax.set_xlabel("Risk Level")
    ax.set_ylabel("Number of Projects")

    return fig


def plot_cost_vs_delay(data):
    df = pd.DataFrame(data)

    fig, ax = plt.subplots()
    ax.scatter(df["cost_overrun_percent"], df["delay_days"])
    ax.set_xlabel("Cost Overrun (%)")
    ax.set_ylabel("Delay (Days)")
    ax.set_title("Cost Overrun vs Delay")

    return fig

# ========================= MODULES ========================= #

# ---------------- Vendor Ranking ----------------
if menu == "Vendor Ranking":
    st.header("Vendor Ranking")

    user_query = st.text_input(
        "Vendor query (e.g. 'top 5 low risk', 'high risk vendors')"
    )

    try:
        res = requests.get(
            f"{BASE_URL}/vendors/rank",
            params={"user_query": user_query},
            timeout=5
        )
        res.raise_for_status()
        show_centered_table(res.json())
    except Exception as e:
        st.error(f"Backend error: {e}")

# ---------------- RFQ Bid Evaluation ----------------
elif menu == "RFQ Bid Evaluation":
    st.header("RFQ Bid Evaluation")

    try:
        res = requests.get(f"{BASE_URL}/rfq/bids/evaluate", timeout=5)
        res.raise_for_status()
        show_centered_table(res.json())
    except Exception as e:
        st.error(f"Backend error: {e}")

# ---------------- Negotiation Suggestions ----------------
elif menu == "Negotiation Suggestions":
    st.header("Negotiation Suggestions")

    try:
        res = requests.get(f"{BASE_URL}/negotiation/suggestions", timeout=5)
        res.raise_for_status()
        show_centered_table(res.json())
    except Exception as e:
        st.error(f"Backend error: {e}")

# ---------------- Fraud Detection ----------------
elif menu == "Fraud Detection":
    st.header("Invoice Fraud Detection")

    user_query = st.text_input(
        "Fraud query (e.g. 'duplicate invoices', 'high anomaly')"
    )

    try:
        res = requests.get(
            f"{BASE_URL}/fraud/invoices",
            params={"user_query": user_query},
            timeout=5
        )
        res.raise_for_status()
        show_centered_table(res.json())
    except Exception as e:
        st.error(f"Backend error: {e}")

# ---------------- Predictive Analytics ----------------
elif menu == "Predictive Analytics":
    st.header("Project Cost and Delay Prediction")

    st.caption(
        "Examples: high, only high risk, summary, explain project risks"
    )

    user_query = st.text_input(
        "Ask your question in plain English"
    )

    try:
        res = requests.get(
            f"{BASE_URL}/predict/project-risk",
            params={"user_query": user_query},
            timeout=5
        )
        res.raise_for_status()
        data = res.json()

        # Table output
        if isinstance(data, list) and data and isinstance(data[0], dict):
            show_centered_table(data)

            st.subheader("Risk Insights")
            col1, col2 = st.columns(2)
            with col1:
                st.pyplot(plot_risk_distribution(data))
            with col2:
                st.pyplot(plot_cost_vs_delay(data))

        # Text explanation
        elif isinstance(data, list):
            st.subheader("Explanation")
            for line in data:
                st.write(line)

        # Summary output
        else:
            st.subheader("Summary")
            st.json(data)

    except Exception as e:
        st.error(f"Backend error: {e}")
