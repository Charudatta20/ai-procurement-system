import pandas as pd
from intent_parser.fraud.fraud_intent_parser import parse_fraud_intent

DATA_PATH = "data/invoice.csv"

def detect_invoice_fraud(user_query: str = ""):
    df = pd.read_csv(DATA_PATH)

    # Duplicate detection (based on available columns)
    df["duplicate_flag"] = df.duplicated(
        subset=["vendor_id", "invoice_amount"],
        keep=False
    )

    # Anomaly detection (safe)
    std = df["invoice_amount"].std()
    if std == 0 or pd.isna(std):
        df["anomaly_score"] = 0
    else:
        df["anomaly_score"] = (
            (df["invoice_amount"] - df["invoice_amount"].mean()) / std
        )

    # -------- Intent Parsing --------
    intent = parse_fraud_intent(user_query)

    if intent["only_duplicates"]:
        df = df[df["duplicate_flag"]]

    if intent["high_anomaly"]:
        df = df[df["anomaly_score"].abs() > 2]

    return df[
        [
            "invoice_id",
            "vendor_id",
            "invoice_amount",
            "duplicate_flag",
            "anomaly_score",
            "payment_status",
        ]
    ].to_dict(orient="records")
