import pandas as pd
import numpy as np

'''
# Load the Excel file
file_path =r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\All_Countries(Jan_ Dec) 2025.xlsx"
df = pd.read_excel(file_path,header=None)

print(df.head(8))
print(df.shape)

# View the first 5 rows of data
print(df.head(10))
df.info()
print(df.shape)
print(df.columns)
print(df.dtypes)


# Show rows that contain "Rank" or "Country"
print(df[df.astype(str).apply(
    lambda row: row.str.contains("Rank|Country", case=False, na=False).any(),
    axis=1
)])
# Remove repeated header rows
df = df[~(
    (df[1] == "Rank") &
    (df[2] == "Country") &
    (df[3] == "Jan")
)]

print(df.shape)
print(df.head())
print(df.tail(15))
#Row 0 → report title
#Row 1 → blank
#Rows 3–202 → actual countries
#Row 203 → overall Total
df = df[df[1] != "Total"] #removed "total" row

print(df.shape)
print(df.tail())
df = df[df[2].notna()]

print(df.shape)
print(df.head())
#195 countries ,16 columns
#Column 0 →unnecessary blank column
#Column 1 → Rank
#Column 2 → Country
#Columns 3–14 → Jan–Dec
#Column 15 → Total
df = df.drop(columns=[0])

df.columns = [
    "Rank", "Country",
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
    "Total"
]

print(df.shape)
print(df.columns)
print(df.head())
monthly_columns = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

df["Calculated_Total"] = df[monthly_columns].sum(axis=1)

print(df[["Country", "Total", "Calculated_Total"]].head(10))
#check total is correct by making another column named calculated column
mismatch = df[df["Total"] != df["Calculated_Total"]]

print("Number of mismatches:", len(mismatch))
print(mismatch[["Country", "Total", "Calculated_Total"]])
print(df.dtypes)

numeric_columns = [
    "Rank",
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
    "Total",
    "Calculated_Total"
]
monthly_columns = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]
# Check for missing values after numeric conversion
missing_month_rows = df[df[monthly_columns].isna().any(axis=1)]


print(df.dtypes)
print(df.isnull().sum())

# removed temporary column that check total is correct(calculated total)
df = df.drop(columns=["Calculated_Total"])

print(df.shape)
print(df.head())
print(df.dtypes)

# Applying data preprocessing part for all data sets using a function
def clean_tourism_data(file_path):
    df = pd.read_excel(file_path, header=None)

    print(df[df.astype(str).apply(
        lambda row: row.str.contains("Papua New Guinea", case=False, na=False).any(),
        axis=1
    )])

    # Remove repeated header rows
    header_rows = df.apply(
        lambda row: row.astype(str).str.strip().isin(["Rank", "No"]).any()
                    and row.astype(str).str.strip().eq("Country").any(),
        axis=1
    )

    df = df[~header_rows]




    # Remove unnecessary blank column
    blank_columns = df.columns[df.isna().all()]
    df= df.drop(columns=blank_columns)
    #missing_month_rows = df[df[monthly_columns].isna().any(axis=1)]
    print("Rows with missing monthly values:")
    print(missing_month_rows)

    # Set meaningful column names
    df.columns = [
        "Rank", "Country",
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
        "Total"
    ]
    print(df[df["Country"].isna()])

    df = df[df["Country"].notna()]
    df = df[df["Rank"] != "Total"]

    # Convert numeric columns to numbers
    numeric_columns = [
        "Rank",
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
        "Total"
    ]
    monthly_columns = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    df[numeric_columns] = df[numeric_columns].apply(
        pd.to_numeric,
        errors="coerce"
    )
    # Check for missing values after numeric conversion
   # missing_month_rows = df[df[monthly_columns].isna().any(axis=1)]

    if not missing_month_rows.empty:
        print("Warning: Missing monthly values found")
        print(missing_month_rows)
    else:
        print("No missing monthly values found")
    # Validate Total against monthly values
    calculated_total = df[monthly_columns].sum(axis=1)
    complete_rows = df[monthly_columns].notna().all(axis=1)

    calculated_total = df.loc[complete_rows, monthly_columns].sum(axis=1)

    if not (df.loc[complete_rows, "Total"] == calculated_total).all():
        print("Warning: Total mismatch found")
    else:
        print("All complete rows have matching totals")
    df = df.reset_index(drop=True)

    return df

# 2025 test
#test_df = clean_tourism_data(file_path)
#print(test_df.shape)

#print(test_df.shape)
#print(test_df.head())
#print(test_df.columns)
df_2025 = df.copy()
df_2025.to_csv(
    "../data/Processed/tourism_2025_cleaned.csv",
    index=False
)

# 2024 raw file
file_path_2024 = r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\All-Countries-(Jan-Dec)2024.xlsx"
df_2024 = pd.read_excel(file_path_2024, header=None)

#print("Shape:", df_2024.shape)
#print(df_2024.head(10))
#print("Columns:", df_2024.columns)
#print(df_2024.iloc[1].tolist())

test_2024 = clean_tourism_data(file_path_2024)

#print("Cleaned 2024 shape:", test_2024.shape)
#print(test_2024.head())
#print(test_2024.columns.tolist())


calculated_total = test_2024[monthly_columns].sum(axis=1)

mismatch = test_2024[test_2024["Total"] != calculated_total]

print("Number of mismatches:", len(mismatch))
print(mismatch[["Country", "Total"]].head())

#2023 data set

file_path_2023 = r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\All Countries( Jan _ Dec)2023.xlsx"
#test_2023 = clean_tourism_data(file_path_2023) # call the function

df_2023 = pd.read_excel(file_path_2023, header=None)


#print("2023 before:", df_2023.shape)

#df_2023_test = df_2023.copy()

#df_2023_test = df_2023_test.drop(columns=[0])

#print("2023 after:", df_2023_test.shape)
#test_2023 = clean_tourism_data(file_path_2023)

#print("Cleaned 2023 shape:", test_2023.shape)
#print(test_2023.head())

# 2022 data set
file_path_2022 = r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\All Countries (Jan - Dec)2022.xlsx"

df_2022 = clean_tourism_data(file_path_2022)

print("Cleaned 2022 shape:", df_2022.shape)
print(df_2022.head())
print(df_2022.columns)




# 2021 DATASET - DATA UNDERSTANDING AND PREPROCESSING


# Define the file path of the original 2021 Excel dataset.
# The 'r' prefix treats backslashes as literal characters
# in the Windows file path.
file_path_2021 = r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\Tourist Arrival - (Jan-Dec)2021.xlsx"

# Read the Excel file without assigning the first row as column headers.
# header=None allows us to inspect the original structure of the file.
df_2021 = pd.read_excel(file_path_2021, header=None)

# Display the original dataset dimensions and first few rows
# to understand its structure.
print("2021 Raw Data Shape:", df_2021.shape)
print(df_2021.head(10))
print(df_2021.iloc[:6].to_string())

# Display the first 30 unique non-missing values in column index 2.
# This helps identify country names and alphabetical separator rows.
print(df_2021.iloc[:, 2].dropna().unique()[:30])


#2021 data set

# 1. REMOVE ALPHABETICAL SEPARATOR ROWS


# Extract the third column, convert its values to strings,
# and remove leading and trailing spaces.
# This column contains country names and alphabetical markers.
country_column = df_2021.iloc[:, 2].astype(str).str.strip()

# Identify rows containing exactly one uppercase letter (A-Z).
# These rows are alphabetical separators, not actual country records.
separator_rows = country_column.str.fullmatch(r"[A-Z]", na=False)

# Display the number and contents of the identified separator rows.
print("Number of separator rows:", separator_rows.sum())
print(df_2021.loc[separator_rows].to_string())

# Remove the identified alphabetical separator rows.
# The '~' operator selects rows that are NOT separator rows.
df_2021 = df_2021[~separator_rows]

print("Shape after removing separator rows:", df_2021.shape)
print(df_2021.iloc[2:10].to_string())


# 2. SET THE CORRECT HEADER ROW


# The actual column headers are located at row index 2.
# Assign that row as the column names of the DataFrame.
df_2021.columns = df_2021.iloc[2]

# Remove the first three rows because they contain the title,
# blank row, and header row.
# copy() creates a separate DataFrame for subsequent modifications.
df_2021 = df_2021.iloc[3:].copy()

print("Shape after setting headers:", df_2021.shape)
print(df_2021.head())
print(df_2021.columns)



# 3. IDENTIFY AND REMOVE THE UNNECESSARY BLANK COLUMN


# Check whether the first and second columns contain any values.
# This helps identify the unnecessary blank column.
print("First column is completely blank:",
      df_2021.iloc[:, 0].isna().all())

print("Second column is completely blank:",
      df_2021.iloc[:, 1].isna().all())

# Remove the first column because it contains only missing values.
# Keep all remaining columns, including Rank and Country.
df_2021 = df_2021.iloc[:, 1:].copy()

print("Shape after removing blank column:", df_2021.shape)
print(df_2021.head())
print(df_2021.columns)



# 4. ASSIGN MEANINGFUL COLUMN NAMES
# Assign standardized column names to the dataset.
# These names represent the rank, country, monthly arrivals,
# and annual total of each country.
df_2021.columns = [
    "Rank", "Country",
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
    "Total"
]

print("Updated column names:")
print(df_2021.columns.tolist())
print(df_2021.head())



# 5. INSPECT AND REMOVE UNNECESSARY ROWS


# Display the last 15 rows to identify blank rows
# and the summary row at the bottom of the dataset.
print(df_2021.tail(15).to_string())

# Remove rows where every column contains a missing value.
df_2021 = df_2021.dropna(how="all")

print("Shape after removing completely blank rows:", df_2021.shape)
print(df_2021.tail())

# Inspect the overall TOTAL summary row before removing it.
print("TOTAL row:")
print(df_2021[df_2021["Country"] == "TOTAL"].to_string())

# Inspect the final row to identify any remaining blank values.
print("\nLast row values:")
print(df_2021.iloc[-1].to_dict())

print("\nMissing values in last row:")
print(df_2021.iloc[-1].isna())



# 6. HANDLE WHITESPACE AND REMOVE REMAINING BLANK ROWS


# Replace cells containing only whitespace characters with NaN.
# This is necessary because spaces are not automatically treated
# as missing values by pandas.
df_2021 = df_2021.replace(r"^\s*$", np.nan, regex=True)

# Remove rows that contain only missing values after whitespace cleaning.
df_2021 = df_2021.dropna(how="all")

print("Shape after removing blank rows:", df_2021.shape)
print(df_2021.tail())



# 7. REMOVE THE OVERALL TOTAL SUMMARY ROW


# Remove the overall TOTAL row because it represents the combined
# arrivals of all countries, not an individual country.
df_2021 = df_2021[df_2021["Country"] != "TOTAL"]

print("Shape after removing TOTAL row:", df_2021.shape)
print(df_2021.tail())



# 8. CONVERT NUMERIC COLUMNS TO APPROPRIATE DATA TYPES

# Inspect the existing data types before conversion.
print(df_2021.dtypes)

# Define the columns that should contain numeric values.
numeric_columns = [
    "Rank", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Total"
]

# Define the monthly arrival columns separately.
# This list will be used for missing-value checks and total validation.
monthly_columns = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

# Convert the selected columns into numeric values.
# errors="coerce" converts values that cannot be interpreted as numbers
# into NaN, making them easier to identify during data-quality checks.
df_2021[numeric_columns] = df_2021[numeric_columns].apply(
    pd.to_numeric, errors="coerce"
)

# Inspect the data types after numeric conversion.
print(df_2021.dtypes)



# 9. IDENTIFY MISSING MONTHLY VALUES


# Identify country records that contain at least one missing
# value among the 12 monthly arrival columns.
missing_month_rows = df_2021[
    df_2021[monthly_columns].isna().any(axis=1)
]

# Display the records containing missing monthly values.
print("Rows with missing monthly values:")
print(missing_month_rows.to_string())

# Count the number of missing values in each month separately.
print("\nMissing values per month:")
print(df_2021[monthly_columns].isna().sum())



# 10. INSPECT THE ORIGINAL VALUES OF AFFECTED COUNTRIES


# Read the original Excel file again to inspect the raw values
# of the countries with missing monthly data.
# This helps determine whether the missing values were originally blank.
raw_2021 = pd.read_excel(file_path_2021, header=None)

# Display the original Excel rows for CUBA and SOUTH SUDAN.
print(raw_2021[raw_2021[2].astype(str).str.strip().isin(
    ["CUBA", "SOUTH SUDAN"]
)].to_string(index=False))



# 11. COMPARE CALCULATED TOTALS WITH REPORTED TOTALS


# Select the rows containing missing monthly values again.
missing_month_rows = df_2021[
    df_2021[monthly_columns].isna().any(axis=1)
]

# Calculate the sum of the available monthly values for each
# affected country. Pandas sum() skips NaN values by default.
# Compare these calculated values with the reported annual totals.
check_totals = pd.DataFrame({
    "Country": missing_month_rows["Country"],
    "Calculated_Total": missing_month_rows[monthly_columns].sum(axis=1),
    "Reported_Total": missing_month_rows["Total"]
})

print(check_totals)



# 12. HANDLE THE IDENTIFIED MISSING MONTHLY VALUES


# Replace the identified missing monthly values with zero.
# This decision is based on the inspection of the original records
# and the fact that the available monthly values already match
# the reported annual totals for these two countries.
df_2021[monthly_columns] = df_2021[monthly_columns].fillna(0)

# Verify that no missing monthly values remain.
print(df_2021[monthly_columns].isna().sum())



# 13. VALIDATE ANNUAL TOTALS


# Calculate the annual total for each country by adding
# its monthly tourist arrivals from January to December.
calculated_totals = df_2021[monthly_columns].sum(axis=1)

# Identify records where the calculated total differs
# from the annual Total reported in the original Excel file.
total_mismatches = df_2021[
    calculated_totals != df_2021["Total"]
]

# Display the final dataset dimensions and column names.
print("Shape:", df_2021.shape)

print("\nColumn names:")
print(df_2021.columns.tolist())

# Display the data types of all columns.
print("\nData types:")
print(df_2021.dtypes)

# Display the number of records with mismatched annual totals.
print("Number of total mismatches:", len(total_mismatches))

# Display the affected countries if any mismatches are found.
print(total_mismatches[["Country", "Total"]])



# 14. CONVERT MONTHLY ARRIVAL COLUMNS TO INTEGER


# Convert all monthly arrival columns to integer data types.
# Tourist arrival counts are whole numbers, so integer types
# are appropriate for these columns.
df_2021[monthly_columns] = df_2021[monthly_columns].astype(int)

# Display the final data types after conversion.
print(df_2021.dtypes)


#2020 data set
#####################]

file_path_2020 = r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\Tourist Arrivals(Jan-Dec)2020.xlsx"
df_2020 = pd.read_excel(file_path_2020, header=None)
print("2020 Raw Data Shape:", df_2020.shape)
print(df_2020.head(10).to_string())

# Assign the actual header row as the DataFrame column names
df_2020.columns = df_2020.iloc[3]

# Remove the title rows, blank rows, and the header row
df_2020 = df_2020.iloc[4:].copy() #4 th row to end -.copy() create separate data frame

# Display the updated dataset structure
print("Shape after setting headers:", df_2020.shape)


# Remove the first column because it contains no useful data
df_2020 = df_2020.iloc[:, 1:].copy()  # : -all rows,   1:  - all rows except first row

print("Shape after removing empty column:", df_2020.shape)
print("\nFirst 5 records:")
print(df_2020.head().to_string())

print("\nColumn names:")
print(df_2020.columns.tolist())

print("\nFirst 10 records:")
print(df_2020.head(10).to_string())

# Reload the original 2020 Excel dataset
df_2020 = pd.read_excel(file_path_2020, header=None)

print("Original shape:", df_2020.shape)
print("\nOriginal index:")
print(df_2020.index[:6].tolist())

# Assign the actual header row as column names
df_2020.columns = df_2020.iloc[3]

# Keep only the records starting from index 4
df_2020 = df_2020.iloc[4:].copy()

print("Shape after setting headers:", df_2020.shape)
print("\nFirst 5 records:")
print(df_2020.head().to_string())

# Remove the first completely empty column (first column)

df_2020 = df_2020.iloc[:, 1:].copy()

print("Shape after removing empty column:", df_2020.shape)
print("\nFirst 5 records:")
print(df_2020.head().to_string())

# Assign standard column names to the dataset
df_2020.columns = [
    "Rank", "Country",
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
    "Total"
]

print("Column names:")
print(df_2020.columns.tolist())

print("\nFirst 5 records:")
print(df_2020.head().to_string())

# Display the last 15 rows of the dataset
print("Last 15 records:")
print(df_2020.tail(15).to_string())

# Display the current dataset shape
print("\nCurrent shape:", df_2020.shape)

# Remove the summary row where Country is 'Total'
df_2020 = df_2020[df_2020["Country"] != "Total"].copy()

print("Shape after removing TOTAL row:", df_2020.shape)
print("\nLast 5 records:")
print(df_2020.tail().to_string())

# Check the data types of all columns
print("Data types:")
print(df_2020.dtypes)

# Check the current shape
print("\nDataset shape:", df_2020.shape)

# Define columns that should contain numeric values

# i do separate  2 for easy cleaning and validation - numeric_columns –  for conversion : Rank, monthly values and Total convert
# - monthly_columns – later, for checking  missing values and  monthly calculations
numeric_columns = [
    "Rank", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Total"
]

# Define monthly columns separately
monthly_columns = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]
# Convert numeric columns to numeric data types
df_2020[numeric_columns] = df_2020[numeric_columns].apply(
    pd.to_numeric, errors="coerce"
)

print("Data types after conversion:")
print(df_2020.dtypes)
# Check missing values in each column
print("Missing values per column:")
print(df_2020.isnull().sum())

# Display rows containing at least one missing value
missing_rows = df_2020[df_2020.isnull().any(axis=1)]

print("Rows containing missing values:")
print(missing_rows.to_string(index=False))

print("\nNumber of affected rows:", len(missing_rows))


#to know  how country names  and monthly values in the Original Excel file
 #rows divided in to 2 parts
 # to identify problem in the source file or occur durring the cleaning process

# Reload the original 2020 Excel file
raw_2020 = pd.read_excel(file_path_2020, header=None)

# Inspect the original rows around the affected countries
print(raw_2020.iloc[33:39].to_string(index=False))
print("\n------------------------------------\n")
print(raw_2020.iloc[51:61].to_string(index=False))

# Inspect the remaining affected countries in the original Excel file
print(raw_2020.iloc[60:67].to_string(index=False))

print("\n------------------------------------\n")

print(raw_2020.iloc[130:134].to_string(index=False))

print("\n------------------------------------\n")

print(raw_2020.iloc[151:155].to_string(index=False))

# Inspect specific countries using their original rank values
target_ranks = [64, 132, 153]

print(
    raw_2020[raw_2020[1].isin(target_ranks)].to_string(index=False)
)
#find the split rows recorded countries

split_ranks = [32, 33, 50, 51, 55, 56]

print(
    df_2020[df_2020["Rank"].isin(split_ranks)].to_string(index=False)
)
#one country data in 2 rows, so have to add them to one row
# Find the row indexes using Rank
first_idx = df_2020.index[df_2020["Rank"] == 32][0]
second_idx = df_2020.index[df_2020["Rank"] == 33][0]

# Get the two rows
row1 = df_2020.loc[first_idx].copy()
row2 = df_2020.loc[second_idx].copy()

# Combine the two rows
combined_row = row1.combine_first(row2)

# Update country name and rank
combined_row["Country"] = "CENTRAL AFRICAN REPUBLIC"
combined_row["Rank"] = 32

# Update the first row and remove the second row
df_2020.loc[first_idx] = combined_row
df_2020 = df_2020.drop(index=second_idx)

# Display the combined record
print(df_2020[df_2020["Rank"] == 32].to_string(index=False))

# Find the two rows using Rank
first_idx = df_2020.index[df_2020["Rank"] == 50][0]
second_idx = df_2020.index[df_2020["Rank"] == 51][0]

# Get the two rows
row1 = df_2020.loc[first_idx].copy()
row2 = df_2020.loc[second_idx].copy()

# Combine the rows
combined_row = row1.combine_first(row2)

# Update country name and rank
combined_row["Country"] = "DOMINICAN REPUBLIC"
combined_row["Rank"] = 50

# Update the first row and remove the second row
df_2020.loc[first_idx] = combined_row
df_2020 = df_2020.drop(index=second_idx)

# Display the combined record
print(df_2020[df_2020["Rank"] == 50].to_string(index=False))

# Find the two rows using Rank
first_idx = df_2020.index[df_2020["Rank"] == 55][0]
second_idx = df_2020.index[df_2020["Rank"] == 56][0]

# Get the two rows
row1 = df_2020.loc[first_idx].copy()
row2 = df_2020.loc[second_idx].copy()

# Combine the rows
combined_row = row1.combine_first(row2)

# Update country name and rank
combined_row["Country"] = "EQUATORIAL GUINEA"
combined_row["Rank"] = 55

# Update the first row and remove the second row
df_2020.loc[first_idx] = combined_row
df_2020 = df_2020.drop(index=second_idx)

# Display the combined record
print(df_2020[df_2020["Rank"] == 55].to_string(index=False))

####################################################################
# Check the updated dataset shape
print("Dataset shape:", df_2020.shape)

# Check the total number of country records
print("Number of countries:", len(df_2020))

# Check whether split country names still exist
print("\nCheck combined country names:")
print(
    df_2020[df_2020["Country"].isin([
        "CENTRAL AFRICAN REPUBLIC",
        "DOMINICAN REPUBLIC",
        "EQUATORIAL GUINEA"
    ])][["Rank", "Country", "Total"]]
)
####################################################
# Check missing values after combining split country records
print("Missing values after combining:")
print(df_2020.isnull().sum())

# Display rows that still contain missing values
missing_rows = df_2020[df_2020.isnull().any(axis=1)]

print("\nRemaining rows with missing values:")
print(missing_rows.to_string(index=False))

print("\nNumber of affected rows:", len(missing_rows))
################################################################
# Calculate monthly totals while ignoring NaN values
calculated_totals = missing_rows[monthly_columns].sum(axis=1)

# Compare calculated totals with reported totals
comparison = pd.DataFrame({
    "Country": missing_rows["Country"],
    "Calculated_Total": calculated_totals,
    "Reported_Total": missing_rows["Total"]
})

comparison["Match"] = (
    comparison["Calculated_Total"] == comparison["Reported_Total"]
)

print(comparison.to_string(index=False))
#######################################################
missing_countries = [
    "ANDORRA",
    "DJIBOUTI",
    "GABON",
    "PAPUA NEW GUINEA",
    "SIERRA LEONE"
]

affected_records = df_2020[df_2020["Country"].isin(missing_countries)]

print(affected_records.to_string(index=False))
##########################################################3
print(df_2020.loc[df_2020["Country"] == "ANDORRA", "Mar"])

#Replace only the five identified missing values
df_2020.loc[
    df_2020["Country"] == "ANDORRA",
    "Mar"
] = 0
print(df_2020.loc[df_2020["Country"] == "ANDORRA", "Mar"])
#update remaining monthly rows
df_2020.loc[df_2020["Country"] == "DJIBOUTI", "Mar"] = 0

df_2020.loc[df_2020["Country"] == "GABON", ["Feb", "Mar"]] = 0

df_2020.loc[df_2020["Country"] == "PAPUA NEW GUINEA", "Mar"] = 0

df_2020.loc[df_2020["Country"] == "SIERRA LEONE", "Feb"] = 0

updated_records = df_2020[df_2020["Country"].isin(missing_countries)]

print(updated_records.to_string(index=False))
#########################################################
#find any missing value in the whole data set
print("\nMissing values in each column:")
print(df_2020.isnull().sum())
months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

df_2020["Calculated_Total"] = df_2020[months].sum(axis=1)

print(df_2020[["Country", "Calculated_Total", "Total"]].head(10))
df_2020["Match"] = df_2020["Calculated_Total"] == df_2020["Total"]

print("Total mismatches:", (~df_2020["Match"]).sum())

print(df_2020.loc[
    df_2020["Match"] == False,
    ["Country", "Calculated_Total", "Total"]
])
print("Total Tourist Arrivals in 2020:",
      df_2020["Calculated_Total"].sum())
'''


#2026 data set jan- sep
# Load 2026 raw tourism data

file_path_2026 = r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\All_Countries_Jan-Sep _2026.xlsx"
df_2026 = pd.read_excel(file_path_2026, header=None)

print("2026 Raw Dataset")
print(df_2026.head(15))

print("\nDataset Shape:")
print(df_2026.shape)

print("\nDataset Information:")
df_2026.info()

# Set column headers using row index 2

df_2026.columns = df_2026.iloc[2]

# Remove rows above the actual data
df_2026 = df_2026.iloc[3:].reset_index(drop=True)

# Remove completely empty columns
df_2026 = df_2026.dropna(axis=1, how="all")

print("Shape after setting headers:")
print(df_2026.shape)

print("\nColumn names:")
print(df_2026.columns.tolist())

print("\nFirst 10 records:")
print(df_2026.head(10))
# Check completely empty rows

print("Completely empty rows:")
print(df_2026.isnull().all(axis=1).sum())

# Check repeated header rows

print("\nRepeated header rows:")
print(df_2026[df_2026["Rank"] == "Rank"])

# Check rows with missing Country names

print("\nRows with missing Country:")
print(df_2026[df_2026["Country"].isnull()])

# Remove repeated header rows
df_2026 = df_2026[df_2026["Rank"] != "Rank"]

# Remove the final Total row
df_2026 = df_2026[df_2026["Country"].notna()]

# Reset index
df_2026 = df_2026.reset_index(drop=True)

print("Shape after removing unnecessary rows:")
print(df_2026.shape)

print("\nLast 5 records:")
print(df_2026.tail())

print("\nDataset information:")
df_2026.info()

# Define numeric columns
numeric_columns = [
    "Rank", "Jan", "Feb", "March", "April",
    "May", "June", "July", "Aug", "Sep", "Total"
]

# Convert columns to numeric
for col in numeric_columns:
    df_2026[col] = pd.to_numeric(df_2026[col], errors="coerce") #if there is available that can not be converted to numeric, it gives nan

print("Data types after conversion:")
print(df_2026.dtypes)

print("\nDataset information:")
df_2026.info()

# Check missing values in each column

print("Missing values in each column:")
print(df_2026.isnull().sum())

print("\nTotal missing values:")
print(df_2026.isnull().sum().sum())

# Define monthly columns
monthly_columns = [
    "Jan", "Feb", "March", "April", "May",
    "June", "July", "Aug", "Sep"
]

# Calculate total arrivals for each country
calculated_total = df_2026[monthly_columns].sum(axis=1)

# Compare calculated totals with reported totals
matches = calculated_total == df_2026["Total"]

print("Total mismatches:", (~matches).sum())

print("\nRows where totals do not match:")
print(df_2026.loc[~matches, ["Country", "Total"]].assign(
    Calculated_Total=calculated_total[~matches]
))
# Calculate overall monthly arrivals

monthly_totals_2026 = df_2026[monthly_columns].sum()

print("Overall Monthly Tourist Arrivals - 2026")
print(monthly_totals_2026)

print("\nTotal Tourist Arrivals (January - September):")
print(monthly_totals_2026.sum())

print("\nReported Total from Excel:")
print(df_2026["Total"].sum())

# Save cleaned 2026 dataset

df_2026.to_csv(
    "../data/Processed/tourism_2026_cleaned.csv",
    index=False
)

print("2026 cleaned dataset saved successfully!")


'''
df_2021.to_csv(
    "../data/Processed/tourism_2021_cleaned.csv",
    index=False
)
df_2022.to_csv(
    "../data/Processed/tourism_2022_cleaned.csv",
    index=False
)
df_2023.to_csv(
    "../data/Processed/tourism_2023_cleaned.csv",
    index=False
)
df_2024.to_csv(
    "../data/Processed/tourism_2024_cleaned.csv",
    index=False
)
df_2025.to_csv(
    "../data/Processed/tourism_2025_cleaned.csv",
    index=False
    
'''







