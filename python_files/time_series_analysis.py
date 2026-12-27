import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

from statsmodels.tsa.seasonal import seasonal_decompose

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

print(df.head())
print(df.shape)

print("Missing Values:")
print(df["Total_Arrivals"].isnull().sum())

print("\nMissing Dates:")
print(df[df["Total_Arrivals"].isnull()])

#linear interpolation for missing values
decomposition_series = df["Total_Arrivals"].interpolate(
    method="linear"
)

print("Missing Values Before:", df["Total_Arrivals"].isnull().sum())
print("Missing Values After:", decomposition_series.isnull().sum())

print("\nInterpolated Values:")
print(decomposition_series.loc["2022-06-01":"2022-08-01"])
print(decomposition_series.loc["2023-04-01":"2023-06-01"])

#additive decomposition
decomposition = seasonal_decompose(
    decomposition_series,
    model="additive",
    period=12
)

decomposition.plot()
plt.tight_layout()
plt.show()


adf_result = adfuller(
    df["Total_Arrivals"].dropna()
)

print("ADF Statistic:", adf_result[0])
print("p-value:", adf_result[1])
print("Critical Values:")

for key, value in adf_result[4].items():
    print(key, ":", value)

#first order differencing
first_diff = decomposition_series.diff().dropna()

print("First Differenced Series:")
print(first_diff.head())

print("\nNumber of Observations:", len(first_diff))

#ADF test for differenced series
adf_diff_result = adfuller(first_diff)

print("ADF Statistic:", adf_diff_result[0])
print("p-value:", adf_diff_result[1])

print("Critical Values:")
for key, value in adf_diff_result[4].items():
    print(key, ":", value)

# ACF plot
plt.figure(figsize=(12, 5))

plot_acf(first_diff, lags=24)

plt.title("ACF Plot - First Differenced Series")
plt.tight_layout()
plt.show()

#PACF plot
plt.figure(figsize=(12, 5))

plot_pacf(first_diff, lags=24)

plt.title("PACF Plot - First Differenced Series")
plt.tight_layout()
plt.show()
 #checking seasonal differencing
seasonal_diff = first_diff.diff(12).dropna()

print("Seasonally Differenced Series:")
print(seasonal_diff.head())

print("\nNumber of Observations:", len(seasonal_diff))
print("\nMissing Values:", seasonal_diff.isnull().sum())

adf_seasonal_result = adfuller(seasonal_diff)
# checking sf it is a stationary series after seasonal differencing

print("\nADF Test - Seasonally Differenced Series")
print("ADF Statistic:", adf_seasonal_result[0])
print("p-value:", adf_seasonal_result[1])

print("\nCritical Values:")
for key, value in adf_seasonal_result[4].items():
    print(key, ":", value)

#seasonal_diff Series ACF and PACF plots

plt.figure(figsize=(12, 5))

plot_acf(seasonal_diff, lags=24)

plt.title("ACF - First and Seasonal Differenced Series")
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 5))

plot_pacf(seasonal_diff, lags=24)

plt.title("PACF - First and Seasonal Differenced Series")
plt.tight_layout()
plt.show()