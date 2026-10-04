import pandas as pd

# Load the Excel file
file_path =r"D:\pycharm files\SriLanka-Tourism-Forcasting\data\Raw\All_Countries(Jan_ Dec) 2025.xlsx"
df = pd.read_excel(file_path,header=None)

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