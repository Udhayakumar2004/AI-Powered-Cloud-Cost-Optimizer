
import streamlit as st
import pandas as pd
import plotly.express as px

from analyzer.cost_analyzer import (
    load_cost_data,
    calculate_total_cost,
    service_wise_cost
)

from analyzer.anomaly_detector import detect_anomalies

st.set_page_config(
    page_title="Cloud Cost Optimizer",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ AI-Powered Cloud Cost Optimizer")

st.caption(
    "Monitor spending, detect anomalies "
    "and optimize cloud expenses."
)

df = pd.read_csv("data/aws_costs.csv")
df["date"] = pd.to_datetime(df["date"])

total = calculate_total_cost(df)

service_costs = service_wise_cost(df)

anomalies = detect_anomalies(df)

anomaly_count = int(anomalies["anomaly"].sum())

col1, col2, col3 = st.columns(3)

col1.metric("Total Cloud Cost", f"${total:.2f}")

col2.metric(
    "Services Monitored",
    df["service"].nunique()
)

col3.metric(
    "Cost Anomalies",
    anomaly_count
)

st.divider()

st.subheader("Service-wise Spending")

service_df = service_costs.reset_index()

fig = px.pie(
    service_df,
    names="service",
    values="cost",
    hole=0.4,
    title="Cloud Spending Distribution"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Daily Cloud Spending")

daily = (
    df.groupby("date")["cost"]
    .sum()
    .reset_index()
)

fig2 = px.line(
    daily,
    x="date",
    y="cost",
    markers=True,
    title="Daily Spending Trend"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Anomaly Detection")

st.dataframe(
    anomalies,
    use_container_width=True
)

st.subheader("Cost Optimization Recommendations")

for _, row in anomalies.iterrows():

    if row["anomaly"]:

        st.warning(
            f"Unusual spending on {row['date']}. "
            f"Total cost: ${row['cost']:.2f}. "
            "Review your AWS resource usage."
        )

st.success("Cloud cost analysis completed!")
