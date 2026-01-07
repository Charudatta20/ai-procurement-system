def parse_user_intent(query: str):
    """
    Convert user text into structured intent
    """

    intent = {
        "filter": None,          # High / Medium / Low
        "format": "table",       # table / summary / text
        "explanation": False
    }

    if not query:
        return intent

    q = query.lower()

    # Risk filtering (tolerant matching)
    if "high" in q:
        intent["filter"] = "High"
    elif "medium" in q:
        intent["filter"] = "Medium"
    elif "low" in q:
        intent["filter"] = "Low"

    # Output format
    if "summary" in q:
        intent["format"] = "summary"

    if "explain" in q or "why" in q:
        intent["explanation"] = True
        intent["format"] = "text"

    return intent
