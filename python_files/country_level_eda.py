import pandas as pd
import os

# Define project paths
base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

processed_path = os.path.join(
    base_path, "data", "Processed"
)
#- __file__ – දcurrently running -Python file location taken
#- dirname() – folder- parent location taken
#- base_path – project root folder identified
#- processed_path – data/Processed folder location identified.

country_df = pd.read_csv(
    os.path.join(processed_path, "tourism_country_monthly.csv")
)

print("Country Dataset Shape:")
print(country_df.shape)

print("\nFirst 10 Rows:")
print(country_df.head(10))

print("\nData Types:")
print(country_df.dtypes)

print("\nMissing Values:")
print(country_df.isnull().sum())

country_total = (
    country_df.groupby("Country")["Arrivals"]
    .sum(min_count=1)
)

print("\nTotal Arrivals by Country:")
print(country_total.head(10))
# after this output there is /nchina as country
#therefore , has to identify china identified as separate country.
#identify country names
china_names = country_df.loc[
    country_df["Country"].str.contains(
        "CHINA", case=False, na=False
    ),
    "Country"
].unique()

print("China-related Country Names:")
for name in china_names:
    print(repr(name)) #repr- used to identify characters not identified yet
#country names standardizing
country_df["Country"] = (
    country_df["Country"]
    .str.strip()
    .str.upper()
)

print("Unique China-related Country Names:")

china_names = country_df.loc[
    country_df["Country"].str.contains(
        "CHINA", na=False
    ),
    "Country"
].unique()

print(china_names)

country_total = (
    country_df.groupby("Country")["Arrivals"]
    .sum(min_count=1)
)

print("\nTotal Arrivals by Country:")
print(country_total.head(10))

top_10_countries = country_total.sort_values(
    ascending=False
).head(10)

print("\nTop 10 Source Countries:")
print(top_10_countries)
import matplotlib.pyplot as plt

'''
plt.figure(figsize=(12, 6))

top_10_countries.sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Source Countries for Sri Lanka Tourism (2020–2026)")
plt.xlabel("Total Tourist Arrivals")
plt.ylabel("Country")
plt.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()
'''
#filter data for top 10 countries
top_10_data = country_df[
    country_df["Country"].isin(top_10_countries.index)
].copy()

print("Top 10 Countries Dataset Shape:")
print(top_10_data.shape)

print("\nCountries Included:")
print(top_10_data["Country"].unique())

top_10_data["Date"] = pd.to_datetime(
    top_10_data["Year"].astype(str) + "-" + top_10_data["Month"],
    format="%Y-%b"
)

top_10_data = top_10_data.sort_values("Date")

print("\nFirst 10 Rows with Date:")
print(top_10_data[["Date", "Country", "Arrivals"]].head(10))

print("\nDate Range:")
print(top_10_data["Date"].min())
print(top_10_data["Date"].max())

#Country-wise Monthly Trend Data making
monthly_country_trend = (
    top_10_data.groupby(["Date", "Country"])["Arrivals"]
    .sum(min_count=1)
    .reset_index()
)

print("\nMonthly Country Trend:")
print(monthly_country_trend.head(15))

print("\nDataset Shape:")
print(monthly_country_trend.shape)

monthly_trend_pivot = monthly_country_trend.pivot(
    index="Date",
    columns="Country",
    values="Arrivals"
)

print("\nMonthly Trend Pivot Table:")
print(monthly_trend_pivot.head())

print("\nPivot Table Shape:")
print(monthly_trend_pivot.shape)

plt.figure(figsize=(15, 8))

for country in monthly_trend_pivot.columns:
    plt.plot(
        monthly_trend_pivot.index,
        monthly_trend_pivot[country],
        label=country
    )

plt.title("Monthly Tourist Arrivals by Top 10 Source Countries (2020–2026)")
plt.xlabel("Year")
plt.ylabel("Number of Tourist Arrivals")

plt.legend(
    title="Countries",
    bbox_to_anchor=(1.05, 1),
    loc="upper left"
)

plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()