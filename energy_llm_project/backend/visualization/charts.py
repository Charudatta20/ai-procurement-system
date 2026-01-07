import pandas as pd
import matplotlib.pyplot as plt

def risk_distribution_chart(data):
    df = pd.DataFrame(data)

    risk_counts = {
        "High": len(df[(df["cost_risk"] == "High") | (df["delay_risk"] == "High")]),
        "Medium": len(df[(df["cost_risk"] == "Medium") | (df["delay_risk"] == "Medium")]),
        "Low": len(df[(df["cost_risk"] == "Low") & (df["delay_risk"] == "Low")]),
    }

    fig, ax = plt.subplots()
    ax.bar(risk_counts.keys(), risk_counts.values())
    ax.set_title("Project Risk Distribution")
    ax.set_ylabel("Number of Projects")
    ax.set_xlabel("Risk Level")

    return fig


def cost_vs_delay_chart(data):
    df = pd.DataFrame(data)

    fig, ax = plt.subplots()
    ax.scatter(df["cost_overrun_percent"], df["delay_days"])
    ax.set_xlabel("Cost Overrun (%)")
    ax.set_ylabel("Delay (Days)")
    ax.set_title("Cost Overrun vs Delay")

    return fig
