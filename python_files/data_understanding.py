import pandas as pd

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

missing_month_rows = df[df[monthly_columns].isna().any(axis=1)]
print("Number of rows with missing monthly values:", len(missing_month_rows))

if not missing_month_rows.empty:
    print("Warning: Missing monthly values found")
    print(missing_month_rows)
else:
    print("No missing monthly values found")

df[numeric_columns] = df[numeric_columns].apply(
    pd.to_numeric, errors="coerce"
)

print(df.dtypes)
print(df.isnull().sum())
# removed temporary column that check tatal is correct(calculated total)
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
    df = df.drop(columns=blank_columns)
    #missing_month_rows = df[df[monthly_columns].isna().any(axis=1)]
    #print("Rows with missing monthly values:")
    #print(missing_month_rows)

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
    missing_month_rows = df[df[monthly_columns].isna().any(axis=1)]

    if not missing_month_rows.empty:
        print("Warning: Missing monthly values found")
        print(missing_month_rows)
    else:
        print("No missing monthly values found")
    # Validate Total against monthly values
    #calculated_total = df[monthly_columns].sum(axis=1)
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

# 2024 raw file inspection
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

file_path_2023 = r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\All Countries( Jan _ Dec)2023.xlsx"
#test_2023 = clean_tourism_data(file_path_2023) # call the function

df_2023 = pd.read_excel(file_path_2023, header=None)


#print("2023 before:", df_2023.shape)

#df_2023_test = df_2023.copy()

#df_2023_test = df_2023_test.drop(columns=[0])

#print("2023 after:", df_2023_test.shape)
test_2023 = clean_tourism_data(file_path_2023)

print("Cleaned 2023 shape:", test_2023.shape)
print(test_2023.head())