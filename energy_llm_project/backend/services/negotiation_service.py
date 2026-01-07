import pandas as pd

DATA_PATH = "data/negotiation.csv"

def negotiation_suggestions():
    df = pd.read_csv(DATA_PATH)

    def suggest(row):
        diff = row["initial_price"] - row["requested_price"]

        if diff >= 30000:
            strategy = "Accept counter-offer"
            counter_price = row["requested_price"]
            risk = "Low"
        elif diff >= 15000:
            strategy = "Negotiate midway"
            counter_price = int((row["initial_price"] + row["requested_price"]) / 2)
            risk = "Medium"
        else:
            strategy = "Reject or renegotiate terms"
            counter_price = row["initial_price"]
            risk = "High"

        return pd.Series([strategy, counter_price, risk])

    df[["ai_strategy", "ai_counter_offer", "negotiation_risk"]] = df.apply(
        suggest, axis=1
    )

    return df[
        [
            "negotiation_id",
            "vendor_id",
            "initial_price",
            "requested_price",
            "ai_strategy",
            "ai_counter_offer",
            "negotiation_risk",
        ]
    ].to_dict(orient="records")
