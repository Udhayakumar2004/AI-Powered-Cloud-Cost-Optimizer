import pandas as pd


def load_cost_data(file_path="data/sample_costs.csv"):
    df = pd.read_csv(file_path)

    df["date"] = pd.to_datetime(df["date"])
    df["cost"] = pd.to_numeric(df["cost"])

    return df


def calculate_total_cost(df):
    return round(df["cost"].sum(), 2)


def service_wise_cost(df):
    result = (
        df.groupby("service")["cost"]
        .sum()
        .sort_values(ascending=False)
    )

    return result


def daily_cost(df):
    return df.groupby("date")["cost"].sum()


if __name__ == "__main__":
    data = load_cost_data()

    print("Total cloud cost:", calculate_total_cost(data))

    print("\nService-wise spending:")
    print(service_wise_cost(data))

    print("\nDaily spending:")
    print(daily_cost(data))
