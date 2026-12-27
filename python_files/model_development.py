import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.stats.diagnostic import acorr_ljungbox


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

df = df.asfreq("MS")

print("Dataset Shape:", df.shape)
print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

print("\nMissing Values:")
print(df["Total_Arrivals"].isnull().sum())

train = df.loc[:"2025-09-01", "Total_Arrivals"]
test = df.loc["2025-10-01":, "Total_Arrivals"]

print("\nTraining Period:")
print(train.index.min(), "to", train.index.max())

print("\nTesting Period:")
print(test.index.min(), "to", test.index.max())

print("\nTraining Observations:", len(train))
print("Testing Observations:", len(test))

print("\nTraining Missing Values:", train.isnull().sum())
print("Testing Missing Values:", test.isnull().sum())


#training missing values handling
train_filled = train.interpolate(method="linear")

print("\nMissing Values After Interpolation:")
print(train_filled.isnull().sum())

# Naive Forecast
naive_forecast = pd.Series(
    train_filled.iloc[-1],
    index=test.index
)

# Seasonal Naive Forecast
seasonal_naive_forecast = train_filled.iloc[-12:].values

seasonal_naive_forecast = pd.Series(
    seasonal_naive_forecast,
    index=test.index
)

print("\nNaive Forecast:")
print(naive_forecast)

print("\nSeasonal Naive Forecast:")
print(seasonal_naive_forecast)

# Evaluation Metrics

def evaluate_model(actual, predicted):
    mae = np.mean(np.abs(actual - predicted))
    rmse = np.sqrt(np.mean((actual - predicted) ** 2))

    return mae, rmse


naive_mae, naive_rmse = evaluate_model(
    test.values,
    naive_forecast.values
)

seasonal_mae, seasonal_rmse = evaluate_model(
    test.values,
    seasonal_naive_forecast.values
)

results = pd.DataFrame({
    "Model": ["Naive", "Seasonal Naive"],
    "MAE": [naive_mae, seasonal_mae],
    "RMSE": [naive_rmse, seasonal_rmse]
})

print("\nBaseline Model Evaluation:")
print(results)

# ARIMA Model

arima_model = ARIMA(
    train_filled,
    order=(1, 1, 1)
)

arima_fit = arima_model.fit()

arima_forecast = arima_fit.forecast(steps=len(test))

print("\nARIMA Forecast:")
print(arima_forecast)

#ARIMA Evaluation
arima_mae, arima_rmse = evaluate_model(
    test.values,
    arima_forecast.values
)

print("\nARIMA Model Evaluation:")
print("MAE:", arima_mae)
print("RMSE:", arima_rmse)

# SARIMA Model

sarima_model = SARIMAX(
    train_filled,
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 12)
)

sarima_fit = sarima_model.fit()

sarima_forecast = sarima_fit.forecast(steps=len(test))

print("\nSARIMA Forecast:")
print(sarima_forecast)

#SARIMA model evaluation
sarima_mae, sarima_rmse = evaluate_model(
    test.values,
    sarima_forecast.values
)

print("\nSARIMA Model Evaluation:")
print("MAE:", sarima_mae)
print("RMSE:", sarima_rmse)

sarima_model_2 = SARIMAX(
    train_filled,
    order=(1, 1, 1),
    seasonal_order=(0, 0, 1, 12)
)

# one more SARIMA candidate
#without seasonal differensing model, find if it wants D=1
sarima_fit_2 = sarima_model_2.fit()

sarima_forecast_2 = sarima_fit_2.forecast(
    steps=len(test)
)

sarima_mae_2, sarima_rmse_2 = evaluate_model(
    test.values,
    sarima_forecast_2.values
)

print("\nSARIMA Model 2 Evaluation:")
print("MAE:", sarima_mae_2)
print("RMSE:", sarima_rmse_2)

#Model development checking-find if errors are random & if there is auto correlation
# Residual Analysis - Seasonal Naive

seasonal_naive_residuals = (
    test - seasonal_naive_forecast
)

print("\nSeasonal Naive Residuals:")
print(seasonal_naive_residuals.head())

print("\nResidual Mean:")
print(seasonal_naive_residuals.mean())

# Ljung-Box Test- for find if there autocorrelation

ljung_box_result = acorr_ljungbox(
    seasonal_naive_residuals,
    lags=[6],
    return_df=True
)

print("\nLjung-Box Test:")
print(ljung_box_result)