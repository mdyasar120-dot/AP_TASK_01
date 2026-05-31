import pandas as pd

# Load Dataset
df = pd.read_csv("Superstore.csv", encoding="latin1")

print("="*50)
print("DATASET OVERVIEW")
print("="*50)
print("Rows, Columns:", df.shape)

print("\n\nDATA TYPES")
print(df.dtypes)

print("\n\nFIRST 5 ROWS")
print(df.head())

# -----------------------------
# DATA DICTIONARY
# -----------------------------
data_dict = pd.DataFrame({
    "Column": df.columns,
    "Data Type": [str(dtype) for dtype in df.dtypes]
})

data_dict.to_csv("Data_Dictionary.csv", index=False)

# -----------------------------
# MISSING VALUES
# -----------------------------
print("\n\nMISSING VALUES")
print(df.isnull().sum())

# -----------------------------
# DUPLICATES
# -----------------------------
duplicates = df.duplicated().sum()
print("\n\nDUPLICATE ROWS:", duplicates)

# Remove duplicates
df = df.drop_duplicates()

# -----------------------------
# DATE CONVERSION
# -----------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# -----------------------------
# FEATURE ENGINEERING
# -----------------------------
df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month

df["Profit Margin (%)"] = (
    df["Profit"] / df["Sales"]
) * 100

# -----------------------------
# OUTLIER DETECTION
# -----------------------------
def detect_outliers(column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower) |
        (df[column] > upper)
    ]

    return len(outliers)

print("\n\nOUTLIER ANALYSIS")
print("Sales Outliers:", detect_outliers("Sales"))
print("Profit Outliers:", detect_outliers("Profit"))
print("Quantity Outliers:", detect_outliers("Quantity"))

# -----------------------------
# SUMMARY REPORT
# -----------------------------
report = f"""
DATA QUALITY REPORT

Total Rows: {df.shape[0]}
Total Columns: {df.shape[1]}

Missing Values:
{df.isnull().sum()}

Duplicate Rows Removed:
{duplicates}

Outliers:
Sales -> {detect_outliers('Sales')}
Profit -> {detect_outliers('Profit')}
Quantity -> {detect_outliers('Quantity')}
"""

with open("Data_Quality_Report.txt", "w") as f:
    f.write(report)

# -----------------------------
# SAVE CLEANED DATASET
# -----------------------------
df.to_csv("cleaned_superstore.csv", index=False)

print("\n\nFILES GENERATED SUCCESSFULLY")
print("1. cleaned_superstore.csv")
print("2. Data_Dictionary.csv")
print("3. Data_Quality_Report.txt")
print("\nTask 1 Completed Successfully!")