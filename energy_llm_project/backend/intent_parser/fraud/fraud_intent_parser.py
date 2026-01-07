def parse_fraud_intent(query: str):
    intent = {
        "only_duplicates": False,
        "high_anomaly": False
    }

    if not query:
        return intent

    q = query.lower()

    if "duplicate" in q:
        intent["only_duplicates"] = True

    if "high" in q:
        intent["high_anomaly"] = True

    return intent
