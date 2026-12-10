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