
import boto3
import pandas as pd
from datetime import date, timedelta


def get_aws_costs():

    client = boto3.client(
        "ce",
        region_name="us-east-1"
    )

    end_date = date.today()
    start_date = end_date - timedelta(days=30)

    response = client.get_cost_and_usage(
        TimePeriod={
            "Start": start_date.isoformat(),
            "End": end_date.isoformat()
        },
        Granularity="DAILY",
        Metrics=["UnblendedCost"],
        GroupBy=[
            {
                "Type": "DIMENSION",
                "Key": "SERVICE"
            }
        ]
    )

    records = []

    for period in response["ResultsByTime"]:

        for group in period["Groups"]:

            records.append({
                "date": period["TimePeriod"]["Start"],
                "service": group["Keys"][0],
                "cost": float(
                    group["Metrics"]["UnblendedCost"]["Amount"]
                )
            })

    df = pd.DataFrame(
        records,
        columns=["date", "service", "cost"]
    )

    return df


if __name__ == "__main__":

    df = get_aws_costs()

    df.to_csv(
        "data/aws_costs.csv",
        index=False
    )

    print("AWS billing data collected successfully!")

    print(df.head(10))
