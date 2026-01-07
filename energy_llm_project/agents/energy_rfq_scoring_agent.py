import pandas as pd
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models import ChatOllama

# -----------------------------
# Load RFQ Vendor Data
# -----------------------------
def load_vendor_data():
    return pd.read_csv("data/energy_vendors.csv")


# -----------------------------
# RFQ Scoring Logic (Rule-based)
# -----------------------------
def calculate_rfq_score(row):
    score = 0

    # Lower price = higher score
    if row["price_per_unit"] <= 6:
        score += 30
    elif row["price_per_unit"] <= 6.5:
        score += 20
    else:
        score += 10

    # Reliability
    score += row["reliability_score"] * 5

    # Contract duration
    if row["contract_duration_months"] >= 36:
        score += 20
    elif row["contract_duration_months"] >= 24:
        score += 10

    # Penalty for incidents
    score -= row["past_incidents"] * 10

    return score


# -----------------------------
# RFQ Analysis Agent (LLM)
# -----------------------------
def run_rfq_analysis():
    df = load_vendor_data()

    df["rfq_score"] = df.apply(calculate_rfq_score, axis=1)
    df_sorted = df.sort_values(by="rfq_score", ascending=False)

    vendor_summary = ""
    for _, row in df_sorted.iterrows():
        vendor_summary += f"""
Vendor: {row['vendor_name']}
RFQ Score: {row['rfq_score']}
Price: {row['price_per_unit']}
Reliability: {row['reliability_score']}
Incidents: {row['past_incidents']}
---
"""

    prompt = PromptTemplate(
        input_variables=["rfq_data"],
        template="""
You are an Energy RFQ Evaluation AI.

Based on the RFQ scores and vendor details:
1. Rank vendors from best to worst
2. Suggest which vendor should be awarded the RFQ
3. Explain reasoning briefly

RFQ Data:
{rfq_data}

Answer in bullet points.
"""
    )

    llm = ChatOllama(
        model="phi3:mini",
        temperature=0.2
    )

    response = llm.invoke(
        prompt.format(rfq_data=vendor_summary)
    ).content

    return response


# -----------------------------
# Run Script
# -----------------------------
if __name__ == "__main__":
    print("\nENERGY RFQ SCORING RESULT:\n")
    print(run_rfq_analysis())
