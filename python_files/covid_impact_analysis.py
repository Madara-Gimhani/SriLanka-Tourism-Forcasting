import pandas as pd
import os
import matplotlib.pyplot as plt

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
processed_path = os.path.join(base_path, "data", "Processed")

df = pd.read_csv(
    os.path.join(processed_path, "tourism_monthly_totals.csv")
)

print(df.head())
print(df.shape)

#date coulmn
df["Date"] = pd.to_datetime(
    df["Year"].astype(str) + "-" + df["Month"],
    format="%Y-%b"
)

df = df.sort_values("Date")

print(df[["Date", "Total_Arrivals"]].head())

def classify_period(date):
    if date < pd.Timestamp("2020-04-01"):
        return "Pre-COVID"
    elif date < pd.Timestamp("2022-01-01"):
        return "COVID Impact"
    else:
        return "Recovery"

df["Period"] = df["Date"].apply(classify_period)

period_summary = df.groupby("Period")["Total_Arrivals"].agg(
    ["count", "mean", "min", "max"]
)

print(period_summary)

period_summary["mean"].plot(
    kind="bar",
    figsize=(9, 5),
    title="Average Monthly Tourist Arrivals: COVID-19 Impact"
)

plt.xlabel("Period")
plt.ylabel("Average Tourist Arrivals")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()