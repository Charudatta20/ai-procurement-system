import pandas as pd
from intent_parser.intent_parser import parse_user_intent

DATA_PATH = "data/project_performance.csv"

def predict_project_risk(user_query: str = ""):
    df = pd.read_csv(DATA_PATH)

    # Calculations
    df["cost_overrun_percent"] = (
        (df["actual_cost"] - df["planned_cost"]) / df["planned_cost"]
    ) * 100

    df["delay_days"] = df["actual_days"] - df["planned_days"]

    def delay_risk(delay):
        if delay <= 0:
            return "Low"
        elif delay <= 15:
            return "Medium"
        return "High"

    def cost_risk(overrun):
        if overrun <= 5:
            return "Low"
        elif overrun <= 15:
            return "Medium"
        return "High"

    df["delay_risk"] = df["delay_days"].apply(delay_risk)
    df["cost_risk"] = df["cost_overrun_percent"].apply(cost_risk)

    # -------- USER INTENT --------
    intent = parse_user_intent(user_query)

    # -------- FILTER --------
    if intent["filter"]:
        df = df[
            (df["cost_risk"] == intent["filter"]) |
            (df["delay_risk"] == intent["filter"])
        ]

    # -------- SUMMARY --------
    if intent["format"] == "summary":
        return {
            "total_projects": len(df),
            "high_risk_projects": len(
                df[(df["cost_risk"] == "High") | (df["delay_risk"] == "High")]
            ),
            "medium_risk_projects": len(
                df[(df["cost_risk"] == "Medium") | (df["delay_risk"] == "Medium")]
            ),
            "low_risk_projects": len(
                df[(df["cost_risk"] == "Low") & (df["delay_risk"] == "Low")]
            ),
        }

    # -------- TEXT EXPLANATION --------
    if intent["format"] == "text":
        explanations = []
        for _, row in df.iterrows():
            explanations.append(
                f"Project {row['project_id']} has "
                f"{row['cost_risk']} cost risk and "
                f"{row['delay_risk']} delay risk."
            )
        return explanations

    # -------- DEFAULT TABLE --------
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
    ].to_dict(orient="records")
