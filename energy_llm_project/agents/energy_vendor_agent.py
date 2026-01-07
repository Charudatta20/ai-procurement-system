import pandas as pd
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

# -----------------------------
# Load Energy Vendor Demo Data
# -----------------------------
def load_vendor_data():
    return pd.read_csv("data/energy_vendors.csv")


# ---------------------------------
# Convert Structured Data → LLM Text
# ---------------------------------
def vendors_to_text(df):
    text = ""
    for _, row in df.iterrows():
        text += f"""
Vendor Name: {row['vendor_name']}
Energy Type: {row['energy_type']}
Price per Unit: {row['price_per_unit']}
Reliability Score: {row['reliability_score']}
Contract Duration: {row['contract_duration_months']} months
Past Incidents: {row['past_incidents']}
Region: {row['region']}
---
"""
    return text


# ---------------------------------
# Energy Vendor Analysis Agent
# ---------------------------------
def run_energy_vendor_analysis():
    df = load_vendor_data()
    vendor_text = vendors_to_text(df)

    prompt = PromptTemplate(
        input_variables=["vendor_data"],
        template="""
You are an expert Energy Procurement Analyst AI.

Analyze the following energy vendors and provide:
1. Best vendor for a long-term energy contract
2. High-risk vendors
3. Clear reasoning for each decision

Vendor Data:
{vendor_data}

Answer in clean bullet points.
"""
    )

    llm = ChatOllama(
        model="phi3:mini",
        temperature=0.2,
        timeout=120  # prevents infinite waiting
    )

    response = llm.invoke(
        prompt.format(vendor_data=vendor_text)
    ).content

    return response


# -----------------------------
# Run Script
# -----------------------------
if __name__ == "__main__":
    print("\nENERGY VENDOR ANALYSIS RESULT:\n")
    print(run_energy_vendor_analysis())
