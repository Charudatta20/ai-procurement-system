def get_risk_color(risk_level: str):
    if risk_level == "High":
        return "red"
    elif risk_level == "Medium":
        return "orange"
    elif risk_level == "Low":
        return "green"
    return "gray"