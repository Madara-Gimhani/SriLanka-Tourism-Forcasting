import pandas as pd
import os
import matplotlib.pyplot as plt

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
processed_path = os.path.join(base_path, "data", "Processed")

df = pd.read_csv(
    os.path.join(processed_path, "tourism_monthly_totals.csv")
)
print("Missing Values:")
print(df.isnull().sum())

print("\nRows with Missing Values:")
print(df[df.isnull().any(axis=1)])

country_df = pd.read_csv(
    os.path.join(processed_path, "tourism_country_monthly.csv")
)

missing_country_data = country_df[
    country_df["Arrivals"].isnull()
]

print("Missing Country-level Records:")
print(missing_country_data)

