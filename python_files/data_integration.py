
import pandas as pd
import os

# --------------------------------------------------
# STEP 1: Load all cleaned datasets
# --------------------------------------------------

processed_folder = "../data/Processed"

years = range(2020, 2027)

datasets = {}

for year in years:

    file_path = os.path.join(
        processed_folder,
        f"tourism_{year}_cleaned.csv"
    )

    datasets[year] = pd.read_csv(file_path)

# --------------------------------------------------
# STEP 2: Check dataset shapes
# --------------------------------------------------

print("DATASET SHAPES")

for year, df in datasets.items():
    print(f"{year} Shape:", df.shape)

# --------------------------------------------------
# STEP 3: Check column names
# --------------------------------------------------

print("\nDATASET COLUMNS")

for year, df in datasets.items():
    print(f"\n{year} Columns:")
    print(df.columns.tolist())

# --------------------------------------------------
# STEP 4: Check data types
# --------------------------------------------------

print("\nDATA TYPES")

for year, df in datasets.items():
    print(f"\n{year} Data Types:")
    print(df.dtypes)

# --------------------------------------------------
# STEP 5: Check missing values
# --------------------------------------------------

print("\nMISSING VALUES")

for year, df in datasets.items():
    print(f"\n{year} Missing Values:")
    print(df.isnull().sum())

# --------------------------------------------------
# STEP 6: Check first and last rows
# --------------------------------------------------

for year, df in datasets.items():

    print(f"\n{year} First 5 Rows:")
    print(df.head())

    print(f"\n{year} Last 5 Rows:")
    print(df.tail())

print("\nAll datasets loaded and checked successfully.")


# --------------------------------------------------
# STEP 7: Prepare datasets for integration
# --------------------------------------------------

# Standard month names
months_12 = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

# Create separate copies for integration
integration_dfs = {}

for year, df in datasets.items():

    temp = df.copy()

    # Standardize 2026 month names
    if year == 2026:
        temp = temp.rename(columns={
            "March": "Mar",
            "April": "Apr",
            "June": "Jun",
            "July": "Jul"
        })

    # Select only required columns
    if year == 2026:
        required_columns = ["Rank", "Country"] + months_12[:9] + ["Total"]
    else:
        required_columns = ["Rank", "Country"] + months_12 + ["Total"]

    temp = temp[required_columns]

    integration_dfs[year] = temp

# Check prepared datasets
print("\nPREPARED DATASETS")

for year, df in integration_dfs.items():
    print(f"\n{year} Shape:", df.shape)
    print("Columns:", df.columns.tolist())

print("\nAll datasets prepared for integration.")


# --------------------------------------------------
# STEP 8: Convert Wide Format to Long Format
# --------------------------------------------------

monthly_data = []

for year, df in integration_dfs.items():

    # Identify available month columns
    if year == 2026:
        month_columns = months_12[:9]
    else:
        month_columns = months_12

    # Convert wide format into long format
    df_long = df.melt(
        id_vars=["Country"],
        value_vars=month_columns,
        var_name="Month",
        value_name="Arrivals"
    )

    # Add Year column
    df_long["Year"] = year

    monthly_data.append(df_long)

# Combine all years
df_country_monthly = pd.concat(
    monthly_data,
    ignore_index=True
)

# Arrange columns
df_country_monthly = df_country_monthly[
    ["Year", "Month", "Country", "Arrivals"]
]

# Check the combined dataset
print("\nCOUNTRY MONTHLY DATASET")

print("Shape:", df_country_monthly.shape)

print("\nFirst 10 Rows:")
print(df_country_monthly.head(10))

print("\nLast 10 Rows:")
print(df_country_monthly.tail(10))

print("\nData Types:")
print(df_country_monthly.dtypes)

print("\nMissing Values:")
print(df_country_monthly.isnull().sum())
# Check rows with missing Arrivals

print("\nROWS WITH MISSING ARRIVALS")

missing_arrivals = df_country_monthly[
    df_country_monthly["Arrivals"].isnull()
]

print(missing_arrivals)

# Save Country Monthly Dataset

country_output_path = os.path.join(
    processed_folder,
    "tourism_country_monthly.csv"
)

df_country_monthly.to_csv(country_output_path, index=False)

print("\nCountry Monthly Dataset saved successfully.")
print(country_output_path)

# Verify Saved Country Monthly Dataset

df_country_check = pd.read_csv(country_output_path)

print("\nSAVED COUNTRY MONTHLY DATASET")
print("Shape:", df_country_check.shape)

print("\nColumns:")
print(df_country_check.columns.tolist())

print("\nMissing Values:")
print(df_country_check.isnull().sum())

print("\nFirst 5 Rows:")
print(df_country_check.head())

# Create Monthly Total Arrivals Dataset

df_monthly_totals = (
    df_country_monthly
    .groupby(["Year", "Month"], as_index=False)
    .agg(
        Total_Arrivals=(
            "Arrivals",
            lambda x: x.sum(min_count=len(x))
        )
    )
)

print("\nMONTHLY TOTAL ARRIVALS DATASET")
print("Shape:", df_monthly_totals.shape)

print("\nFirst 10 Rows:")
print(df_monthly_totals.head(10))

print("\nMissing Values:")
print(df_monthly_totals.isnull().sum())

# Sort Months in Chronological Order

df_monthly_totals["Month"] = pd.Categorical(
    df_monthly_totals["Month"],
    categories=months_12,
    ordered=True
)

df_monthly_totals = (
    df_monthly_totals
    .sort_values(["Year", "Month"])
    .reset_index(drop=True)
)

print("\nMONTHLY TOTALS AFTER SORTING")
print(df_monthly_totals.head(15))
print("\nLast 10 Rows:")
print(df_monthly_totals.tail(10))

# Save Monthly Total Arrivals Dataset

monthly_output_path = os.path.join(
    processed_folder,
    "tourism_monthly_totals.csv"
)

df_monthly_totals.to_csv(monthly_output_path, index=False)

print("\nMonthly Totals Dataset saved successfully.")
print(monthly_output_path)
# Final Verification

df_country_check = pd.read_csv(country_output_path)
df_monthly_check = pd.read_csv(monthly_output_path)

print("\nFINAL CSV VERIFICATION")

print("\nCountry Monthly Dataset:")
print("Shape:", df_country_check.shape)
print("Missing Values:", df_country_check["Arrivals"].isnull().sum())

print("\nMonthly Totals Dataset:")
print("Shape:", df_monthly_check.shape)
print("Missing Values:", df_monthly_check["Total_Arrivals"].isnull().sum())

print("\nMonth Order:")
print(df_monthly_check["Month"].unique())