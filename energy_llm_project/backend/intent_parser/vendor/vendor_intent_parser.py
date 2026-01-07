def parse_vendor_intent(query: str):
    intent = {
        "risk_filter": None,   # High / Medium / Low
        "top_n": None
    }

    if not query:
        return intent

    q = query.lower()

    if "high" in q:
        intent["risk_filter"] = "High"
    elif "medium" in q:
        intent["risk_filter"] = "Medium"
    elif "low" in q:
        intent["risk_filter"] = "Low"

    if "top" in q:
        for word in q.split():
            if word.isdigit():
                intent["top_n"] = int(word)

    return intent
