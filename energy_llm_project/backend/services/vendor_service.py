import pandas as pd
from intent_parser.vendor.vendor_intent_parser import parse_vendor_intent

DATA_PATH = "data/vendor.csv"

def rank_vendors(user_query: str = ""):
    df = pd.read_csv(DATA_PATH)

    # 🔥 FIX: Strip spaces from column names
    df.columns = df.columns.str.strip()

    # Safety check
    required_cols = [
        "vendor_id",
        "vendor_name",
        "on_time_delivery",
        "quality_rating",
        "compliance_score",
        "risk_flag"
    ]

    for col in required_cols:
        if col not in df.columns:
            raise Exception(f"Missing required column in vendor.csv: {col}")

    # Vendor score calculation
    df["vendor_score"] = (
        df["on_time_delivery"] * 0.4 +
        df["quality_rating"] * 20 * 0.3 +
        df["compliance_score"] * 0.3
    )

    # Intent parsing
    intent = parse_vendor_intent(user_query)
    if intent["risk_filter"]:
     df = df[df["risk_flag"].str.lower() == intent["risk_filter"].lower()]

    df = df.sort_values("vendor_score", ascending=False)

    if intent["top_n"]:
        df = df.head(intent["top_n"])

    return df[
        ["vendor_id", "vendor_name", "vendor_score", "risk_flag"]
    ].to_dict(orient="records")
