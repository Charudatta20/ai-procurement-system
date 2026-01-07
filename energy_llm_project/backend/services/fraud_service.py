import pandas as pd

DATA_PATH = "data/invoice.csv"

def detect_invoice_fraud():
    df = pd.read_csv(DATA_PATH)

    # 1️⃣ Duplicate invoice detection
    df["is_duplicate"] = df.duplicated(
        subset=["vendor_id", "contract_id", "invoice_amount"],
        keep=False
    )

    # 2️⃣ Amount anomaly detection (simple statistical rule)
    mean_amount = df["invoice_amount"].mean()
    std_amount = df["invoice_amount"].std()

    df["is_amount_anomaly"] = df["invoice_amount"] > (mean_amount + 2 * std_amount)

    # 3️⃣ Fraud risk label
    def fraud_risk(row):
        if row["is_duplicate"] or row["is_amount_anomaly"]:
            return "High"
        return "Low"

    df["fraud_risk"] = df.apply(fraud_risk, axis=1)

    return df[
        [
            "invoice_id",
            "vendor_id",
            "invoice_amount",
            "is_duplicate",
            "is_amount_anomaly",
            "fraud_risk",
        ]
    ].to_dict(orient="records")
