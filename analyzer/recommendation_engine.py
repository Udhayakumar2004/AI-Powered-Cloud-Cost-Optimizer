
def generate_recommendations(anomaly_data):

    recommendations = []

    for _, row in anomaly_data.iterrows():

        if row["anomaly"]:

            cost = row["cost"]
            date = row["date"]

            recommendations.append({
                "date": str(date),
                "observed_cost": round(cost, 2),
                "severity": "HIGH",
                "recommendation": (
                    "Unusual cloud spending detected. "
                    "Check EC2 instance hours, EBS volumes, "
                    "data transfer and other service usage."
                )
            })

    return recommendations


if __name__ == "__main__":

    import pandas as pd
    from anomaly_detector import detect_anomalies

    df = pd.read_csv("data/sample_costs.csv")

    anomalies = detect_anomalies(df)

    results = generate_recommendations(anomalies)

    for item in results:
        print("\nAnomaly:", item["date"])
        print("Cost:", item["observed_cost"])
        print("Severity:", item["severity"])
        print("Suggestion:", item["recommendation"])
