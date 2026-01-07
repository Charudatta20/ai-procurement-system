import pandas as pd

DATA_PATH = "data/bid.csv"

def evaluate_bids():
    df = pd.read_csv(DATA_PATH)

    # Normalization helpers
    df["price_score"] = 100 - (df["quoted_price"] / df["quoted_price"].max() * 100)
    df["delivery_score"] = 100 - (df["delivery_days"] / df["delivery_days"].max() * 100)
    df["warranty_score"] = df["warranty_months"] / df["warranty_months"].max() * 100

    # Penalty risk
    df["penalty_risk"] = df["penalty_clause"].apply(
        lambda x: 0 if x == "Yes" else 20
    )

    # Weighted Bid Score
    df["bid_score"] = (
        df["price_score"] * 0.4 +
        df["delivery_score"] * 0.3 +
        df["warranty_score"] * 0.3 -
        df["penalty_risk"]
    )

    # Risk label
    def risk(score):
        if score >= 75:
            return "Low"
        elif score >= 60:
            return "Medium"
        return "High"

    df["risk_level"] = df["bid_score"].apply(risk)

    # Shortlisting
    df["shortlisted"] = df["bid_score"] >= 70

    ranked = df.sort_values(by="bid_score", ascending=False)

    return ranked[
        [
            "bid_id",
            "vendor_id",
            "bid_score",
            "risk_level",
            "shortlisted"
        ]
    ].to_dict(orient="records")
