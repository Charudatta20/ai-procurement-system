import os
import pandas as pd

# Absolute safe path
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # backend/
DATA_PATH = os.path.join(BASE_DIR, "data", "project_performance.csv")


def predict_project_risk():
    # Read CSV
    df = pd.read_csv(DATA_PATH)

    if df.empty:
        return []

    # Convert columns safely
    df["planned_cost"] = pd.to_numeric(df["planned_cost"], errors="coerce")
    df["actual_cost"] = pd.to_numeric(df["actual_cost"], errors="coerce")
    df["planned_days"] = pd.to_numeric(df["planned_days"], errors="coerce")
    df["actual_days"] = pd.to_numeric(df["actual_days"], errors="coerce")

    df = df.dropna()

    # Cost overrun %
    df["cost_overrun_percent"] = (
        (df["actual_cost"] - df["planned_cost"]) / df["planned_cost"]
    ) * 100

    # Delay
    df["delay_days"] = df["actual_days"] - df["planned_days"]

    def risk_level(value):
        if value <= 0:
            return "Low"
        elif value <= 15:
            return "Medium"
        return "High"

    df["cost_risk"] = df["cost_overrun_percent"].apply(risk_level)
    df["delay_risk"] = df["delay_days"].apply(risk_level)

    return df[
        [
            "project_id",
            "vendor_id",
            "planned_cost",
            "actual_cost",
            "cost_overrun_percent",
            "cost_risk",
            "delay_days",
            "delay_risk",
        ]
    ].round(2).to_dict(orient="records")