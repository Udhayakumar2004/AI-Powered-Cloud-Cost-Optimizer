
import pandas as pd


def detect_anomalies(df, threshold=2.0):

    daily = (
        df.groupby("date")["cost"]
        .sum()
        .reset_index()
    )

    mean_cost = daily["cost"].mean()
    std_cost = daily["cost"].std()

    if std_cost == 0 or pd.isna(std_cost):
        daily["z_score"] = 0.0
        daily["anomaly"] = False
        return daily

    daily["z_score"] = (
        (daily["cost"] - mean_cost) / std_cost
    )

    daily["anomaly"] = (
        daily["z_score"].abs() > threshold
    )

    return daily


if __name__ == "__main__":

    df = pd.read_csv("data/sample_costs.csv")

    result = detect_anomalies(df)

    print(result)

    print("\nDetected anomalies:")

    print(result[result["anomaly"] == True])
