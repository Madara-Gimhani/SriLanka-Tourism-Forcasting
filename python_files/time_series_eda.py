import pandas as pd #to load csv and analyze the dataset
import os #to correct the project folder file paths
import matplotlib.pyplot as plt
# Get the project root directory
project_folder: str = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Define the processed data folder
processed_folder = os.path.join(project_folder, "data", "Processed")

# Define the CSV file path
file_path = os.path.join(processed_folder, "tourism_monthly_totals.csv")

# Load the dataset
df = pd.read_csv(file_path)

# Check dataset dimensions
print("Dataset Shape:", df.shape)

# Check column names
print("\nDataset Columns:")
print(df.columns)

# Check data types
print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display rows containing missing values
missing_rows = df[df["Total_Arrivals"].isnull()]

print("\nRows with Missing Values:")
print(missing_rows)
# Check duplicate Year-Month records
duplicate_records = df[df.duplicated(subset=["Year", "Month"], keep=False)]

print("\nDuplicate Year-Month Records:")
print(duplicate_records)
# Check zero values
zero_values = df[df["Total_Arrivals"] == 0]

print("\nRows with Zero Arrivals:")
print(zero_values)

print("\nNumber of Zero Values:", len(zero_values))

# Create Date column
df["Date"] = pd.to_datetime(
    df["Year"].astype(str) + "-" + df["Month"],
    format="%Y-%b"
)
 #- df["Year"].astype(str) – Year converted to string
#- + "-" + – Year , Month hyphen
#- df["Month"] – Jan, Feb, Mar -taking months
#- format="%Y-%b" – Python identify year and abbreviated month name

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Check Date column data type
print("\nDate Column Data Type:")
print(df["Date"].dtype)

# Sort data by Date
df = df.sort_values("Date").reset_index(drop=True)

# Display first and last 5 rows
print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

#- sort_values("Date") –according to Date,  ascending order sort
#- reset_index(drop=True) – after Sort ,row index organize from 0
# Sort data by Date
df = df.sort_values("Date").reset_index(drop=True)

# Display first and last 5 rows
print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

# Set Date as the DataFrame index
df = df.set_index("Date")


# Display the dataset
print("\nTime Series Dataset:")
print(df.head())

# Check index type
print("\nIndex Data Type:")
print(type(df.index))

# Check time interval between observations
#- diff() –calculate difference between Date and previous Date
#- value_counts() – give no of differences
print("\nDate Differences:")
print(df.index.to_series().diff().value_counts())

plt.figure(figsize=(14, 6))

plt.plot(
    df.index,
    df["Total_Arrivals"]
)

plt.title("Monthly Tourist Arrivals in Sri Lanka (2020–2026)")
plt.xlabel("Year")
plt.ylabel("Number of Tourist Arrivals")

plt.grid(True)
plt.show()

print("\nDescriptive Statistics:")
print(df["Total_Arrivals"].describe())

yearly_stats = df.groupby("Year")["Total_Arrivals"].agg(
    ["count", "mean", "std", "min", "max"]
)

print("\nYear-wise Descriptive Statistics:")
print(yearly_stats)

#Trend analysis
#12 month  moving average
df["MA_12"] = df["Total_Arrivals"].rolling(
    window=12
).mean()
#- window=12 → 12 months time period
#- .mean() → that 12 months average
#- MA_12 → new column created
print(df[["Total_Arrivals", "MA_12"]].head(15))
print("\nLast 15 Moving Average Values:")
print(df[["Total_Arrivals", "MA_12"]].tail(15))

print("\nMissing Values in MA_12:")
print(df["MA_12"].isnull().sum())


plt.figure(figsize=(14, 6))

plt.plot(
    df.index,
    df["Total_Arrivals"],
    label="Monthly Tourist Arrivals"
)

plt.plot(
    df.index,
    df["MA_12"],
    label="12-Month Moving Average"
)

plt.title("Sri Lanka Tourism Arrivals - Trend Analysis")
plt.xlabel("Year")
plt.ylabel("Number of Tourist Arrivals")

plt.legend()
plt.grid(True)
plt.show()

#seasonality analysis
monthly_average = df.groupby("Month")["Total_Arrivals"].mean()

print("Monthly Average Tourist Arrivals:")
print(monthly_average)

month_order = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

monthly_average = monthly_average.reindex(month_order)

print("Monthly Average Tourist Arrivals:")
print(monthly_average)

#monthly average bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    monthly_average.index, #12 months
    monthly_average.values #average arrivals respective to each month
)

plt.title("Average Monthly Tourist Arrivals in Sri Lanka (2020–2026)")
plt.xlabel("Month")
plt.ylabel("Average Tourist Arrivals")

plt.grid(axis="y") #visualize horizontal grid lines
plt.show()


#month wise observation count
#Average analysis - how many  observations
#taken for average analysis
monthly_count = df.groupby("Month")["Total_Arrivals"].count()

print("Number of Observations per Month:")
print(monthly_count.reindex(month_order))

df_recent = df[df["Year"].between(2022, 2025)]

monthly_average_recent = (
    df_recent.groupby("Month")["Total_Arrivals"].mean()
)

monthly_average_recent = monthly_average_recent.reindex(month_order)

print("Monthly Average Tourist Arrivals (2022–2025):")
print(monthly_average_recent)

#yearwise monthly pattern
year_month_analysis = df.pivot_table(
    index="Month",
    columns="Year",
    values="Total_Arrivals",
    aggfunc="mean"
)

year_month_analysis = year_month_analysis.reindex(month_order)

print("Year-wise Monthly Tourist Arrivals:")
print(year_month_analysis)

# Each month Highest and Lowest arrivals
print("Highest Arrival Month in Each Year:")
print(year_month_analysis.idxmax())

print("\nLowest Arrival Month in Each Year:")
print(year_month_analysis.idxmin())

# Filter data for 2022–2025
seasonal_data = year_month_analysis[
    [2022, 2023, 2024, 2025]
]

print("Seasonal Data (2022–2025):")
print(seasonal_data)

import seaborn as sns

plt.figure(figsize=(12, 6))

sns.heatmap(
    seasonal_data,
    annot=True,
    fmt=".0f",
    cmap="YlOrRd",
    linewidths=0.5
)

plt.title("Monthly Tourist Arrivals Seasonality (2022–2025)")
plt.xlabel("Year")
plt.ylabel("Month")

plt.show()

df_country = pd.read_csv(
    "../data/Processed/tourism_country_monthly.csv"
)

print("Country Dataset Shape:")
print(df_country.shape)

print("\nFirst 5 Rows:")
print(df_country.head())

print("\nNumber of Unique Countries:")
print(df_country["Country"].nunique())

print("\nMissing Values:")
print(df_country.isnull().sum())

country_totals = (
    df_country.groupby("Country")["Arrivals"]
    .sum()
    .sort_values(ascending=False)
)

top_10_countries = country_totals.head(10)

print("Top 10 Source Countries (2020–2026):")
print(top_10_countries)

# top 10 countries bar chart
plt.figure(figsize=(12, 6))

top_10_countries.sort_values().plot(kind="barh")

plt.title("Top 10 Tourist Source Countries (2020–2026)")
plt.xlabel("Total Tourist Arrivals")
plt.ylabel("Country")
plt.grid(axis="x", alpha=0.3)

plt.show()

#top 10 annual arrivals
print("Unique Countries by Year:")
print(df_country.groupby("Year")["Country"].nunique())

print("\nCountry Name Samples by Year:")

for year in [2020, 2021, 2022]:
    print(f"\n{year}:")
    print(
        df_country[df_country["Year"] == year]["Country"]
        .head(10)
        .tolist()
    )
# above identified capitalize county names given an error solved
df_country["Country"] = (
    df_country["Country"].str.strip().str.title()
)
# Recalculate country totals after standardization

country_totals = (
    df_country.groupby("Country")["Arrivals"]
    .sum()
    .sort_values(ascending=False)
)

top_10_countries = country_totals.head(10)

print("Updated Top 10 Source Countries:")
print(top_10_countries)
top_10_names = top_10_countries.index

yearly_country_arrivals = (
    df_country[df_country["Country"].isin(top_10_names)]
    .groupby(["Year", "Country"])["Arrivals"]
    .sum()
    .unstack()
)

print("Year-wise Arrivals of Top 10 Countries:")
print(yearly_country_arrivals)

#year wise trends
plt.figure(figsize=(14, 7))

for country in yearly_country_arrivals.columns:
    plt.plot(
        yearly_country_arrivals.index,
        yearly_country_arrivals[country],
        marker="o",
        label=country
    )

plt.title("Year-wise Tourist Arrivals by Top 10 Source Countries")
plt.xlabel("Year")
plt.ylabel("Tourist Arrivals")
plt.xticks(yearly_country_arrivals.index)
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.show()

top_10_total = top_10_countries.sum()

print("Total Arrivals from Top 10 Countries:")
print(top_10_total)

total_all_countries = df_country["Arrivals"].sum()

print("Total Arrivals from All Countries:")
print(total_all_countries)
 # top 10 Contribution Percentage

top_10_contribution = (
    top_10_total / total_all_countries
) * 100

print("Top 10 Countries Contribution:")
print(round(top_10_contribution, 2), "%")

#individual country contribution percentage
country_contribution = (
    top_10_countries / total_all_countries
) * 100

country_contribution = country_contribution.sort_values(
    ascending=False
)

print("Individual Country Contribution (%):")
print(country_contribution.round(2))


plt.figure(figsize=(12, 6))

country_contribution.sort_values().plot(kind="barh")

plt.title("Individual Country Contribution to Tourist Arrivals (2020–2026)")
plt.xlabel("Contribution (%)")
plt.ylabel("Country")
plt.grid(axis="x", alpha=0.3)

plt.show()

top_10_monthly = (
    df_country[
        df_country["Country"].isin(top_10_countries.index)
    ]
    .groupby(["Country", "Month"])["Arrivals"]
    .sum()
    .reset_index()
)

print("Top 10 Countries - Monthly Arrivals:")
print(top_10_monthly.head(15))

#monthly average by country
df_country_recent = df_country[
    df_country["Year"].between(2022, 2025)
]

top_10_monthly_avg = (
    df_country_recent[
        df_country_recent["Country"].isin(top_10_countries.index)
    ]
    .groupby(["Country", "Month"])["Arrivals"]
    .mean()
    .reset_index()
)

print("Monthly Average Arrivals (2022–2025):")
print(top_10_monthly_avg.head(15))

# Filter data for 2022–2025
seasonal_data = year_month_analysis[
    [2022, 2023, 2024, 2025]
]

print("Seasonal Data (2022–2025):")
print(seasonal_data)

#monthly seasonality heat map
import seaborn as sns

plt.figure(figsize=(12, 6))

sns.heatmap(
    seasonal_data,
    annot=True,
    fmt=".0f",
    cmap="YlOrRd",
    linewidths=0.5
)

plt.title("Monthly Tourist Arrivals Seasonality (2022–2025)")
plt.xlabel("Year")
plt.ylabel("Month")

plt.show()



