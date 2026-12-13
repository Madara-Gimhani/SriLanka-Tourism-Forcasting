import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

from statsmodels.tsa.statespace.sarimax import SARIMAX

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
processed_path = os.path.join(base_path, "data", "Processed")

df = pd.read_csv(
    os.path.join(processed_path, "tourism_monthly_totals.csv")
)

df["Date"] = pd.to_datetime(
    df["Year"].astype(str) + "-" + df["Month"],
    format="%Y-%b"
)

df = df.sort_values("Date").set_index("Date")

print("Dataset Shape:", df.shape)
print("\nDate Range:")
print(df.index.min(), "to", df.index.max())

print("\nMissing Values:")
print(df["Total_Arrivals"].isna().sum())

#missing value handling before forecasting
ts = df["Total_Arrivals"].interpolate(method="linear")

print("Missing Values after Interpolation:", ts.isna().sum())


print("\nInterpolated Values:")
print(ts.loc[["2022-07-01", "2023-05-01"]])

# Final Forecasting Model - Seasonal Naive

forecast_steps = 12

seasonal_naive_forecast = pd.Series(
    ts.iloc[-12:].values,
    index=pd.date_range(
        start=ts.index[-1] + pd.offsets.MonthBegin(1),
        periods=forecast_steps,
        freq="MS"
    )
)

print("\nNext 12 Months Forecast:")
print(seasonal_naive_forecast)

# Historical Data vs Forecast Visualization

plt.figure(figsize=(14, 6))

plt.plot(
    ts.index,
    ts,
    label="Historical Arrivals"
)

plt.plot(
    seasonal_naive_forecast.index,
    seasonal_naive_forecast,
    label="Forecast",
    linestyle="--"
)

plt.title("Sri Lanka Tourist Arrivals - 12 Month Forecast")
plt.xlabel("Date")
plt.ylabel("Tourist Arrivals")

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Save Forecast Results in to a csv file

forecast_df = seasonal_naive_forecast.reset_index()

forecast_df.columns = ["Date", "Forecast_Arrivals"]

forecast_df["Forecast_Arrivals"] = (
    forecast_df["Forecast_Arrivals"].round().astype(int)
)

output_path = os.path.join(
    processed_path,
    "tourism_arrivals_forecast.csv"
)

forecast_df.to_csv(output_path, index=False)

print("\nForecast Results Saved Successfully!")
print("Saved Path:", output_path)
print("\nForecast Dataset:")
print(forecast_df)