import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "vendor.csv"

def rank_vendors():
    df = pd.read_csv(DATA_PATH)

    # convert safely
    df["experience_years"] = pd.to_numeric(df["experience_years"])
    df["on_time_delivery"] = pd.to_numeric(df["on_time_delivery"])
    df["quality_rating"] = pd.to_numeric(df["quality_rating"])
    df["compliance_score"] = pd.to_numeric(df["compliance_score"])

    df["vendor_score"] = (
        df["experience_years"] * 0.15 +
        df["on_time_delivery"] * 0.30 +
        df["quality_rating"] * 10 * 0.35 +
        df["compliance_score"] * 0.20
    )

    df = df.sort_values("vendor_score", ascending=False)

    return df[[
        "vendor_id",
        "vendor_name",
        "vendor_score",
        "risk_flag"
    ]].round(2).to_dict(orient="records")
