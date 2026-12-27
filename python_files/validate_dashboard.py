import pandas as pd

# Load datasets
monthly = pd.read_csv("../data/Processed/tourism_monthly_totals.csv")
country = pd.read_csv("../data/Processed/tourism_country_monthly.csv")
forecast = pd.read_csv("../data/Processed/tourism_arrivals_forecast.csv")

print("\n--- KPI VALIDATION ---")

print("Total Arrivals:", monthly["Total_Arrivals"].sum())
print("Average Monthly Arrivals:", monthly["Total_Arrivals"].mean())
print("Highest Monthly Arrivals:", monthly["Total_Arrivals"].max())

print("\n--- COUNTRY VALIDATION ---")

print("Unique Countries:", country["Country"].nunique())
print("Missing Country Values:", country["Country"].isna().sum())

print("\n--- TOP 10 COUNTRIES ---")

print(
    country.groupby("Country")["Arrivals"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n--- MONTHLY AVERAGES ---")

monthly["Month"] = pd.to_datetime(
    monthly["Month"], format="%b"
).dt.month

print(
    monthly.groupby("Month")["Total_Arrivals"]
    .mean()
)

print("\n--- FORECAST VALIDATION ---")

print("Forecast Rows:", len(forecast))
print("Forecast Total:", forecast["Forecast_Arrivals"].sum())
print("Forecast Date Range:",
      forecast["Date"].min(), "to", forecast["Date"].max())