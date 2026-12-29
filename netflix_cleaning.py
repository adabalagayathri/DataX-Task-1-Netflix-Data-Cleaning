import pandas as pd
import numpy as np
import os

df = pd.read_csv("dataset/netflix_titles.csv")

print("\n===== FIRST FIVE RECORDS =====")
print(df.head())

print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== DATASET INFORMATION =====")
df.info()

print("\n===== DATASET SUMMARY =====")
print(df.describe(include="all"))

print("\n===== MISSING VALUE ANALYSIS =====")

missing_values = df.isnull().sum()

print("\nMissing values in each column:")
print(missing_values)

missing_percentage = (
    df.isnull().mean() * 100
).round(2)

print("\nMissing value percentage:")
print(missing_percentage)

missing_summary = pd.DataFrame({
    "Missing_Count": missing_values,
    "Missing_Percentage": missing_percentage
})

missing_summary = missing_summary[
    missing_summary["Missing_Count"] > 0
]

print("\n===== MISSING VALUE SUMMARY =====")
print(missing_summary.sort_values(
    by="Missing_Count",
    ascending=False
))

print("\nTotal missing values:",
      df.isnull().sum().sum())

print("\n===== HANDLING MISSING VALUES =====")

columns_to_fill = [
    "director",
    "cast",
    "country",
    "rating",
    "duration"
]

for col in columns_to_fill:
    df[col] = df[col].fillna("Unknown")

print("\nMissing values after filling:")
print(df.isnull().sum())

print("\nTotal missing values remaining:",
      df.isnull().sum().sum())

for col in columns_to_fill:
    print(
        col,
        "Missing values:",
        df[col].isnull().sum()
    )

print("\n===== DUPLICATE ANALYSIS =====")

duplicate_count = df.duplicated().sum()

print("Duplicate rows found:", duplicate_count)

df = df.drop_duplicates()

print("Duplicate rows after cleaning:",
      df.duplicated().sum())

print("Dataset shape after removing duplicates:",
      df.shape)

print("\n===== TEXT STANDARDIZATION =====")

text_columns = [
    "type", "title", "director", "cast",
    "country", "rating", "duration",
    "listed_in", "description"
]

for col in text_columns:
    df[col] = df[col].str.strip()

df["type"] = df["type"].str.title()

print("\nUnique content types:")
print(df["type"].unique())

print("\nText standardization completed!")

print("\n===== DATE CONVERSION =====")

df["date_added"] = pd.to_datetime(
    df["date_added"].astype("string").str.strip(),
    format="%B %d, %Y",
    errors="coerce"
)

print("\nDate column data type:")
print(df["date_added"].dtype)

print("\nFirst five dates:")
print(df["date_added"].head())

print("\nMissing dates after conversion:")
print(df["date_added"].isnull().sum())

print("\n===== DATA TYPE VALIDATION =====")

print(df.dtypes)

print("\nRelease year data type:")
print(df["release_year"].dtype)

print("\nDuration data type:")
print(df["duration"].dtype)

print("\n===== OUTLIER ANALYSIS =====")

numeric_columns = df.select_dtypes(
    include=np.number
).columns

for col in numeric_columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower_limit) |
        (df[col] > upper_limit)
    ]

    print(
        col,
        "- Potential outliers:",
        len(outliers)
    )

print("\nOutlier analysis completed!")

print("\n===== SAVING CLEANED DATASET =====")

os.makedirs("output", exist_ok=True)

df.to_csv(
    "output/netflix_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")
print("File location: output/netflix_cleaned.csv")

print("\n===== FINAL DATA QUALITY CHECK =====")

print("Final dataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nFinal data types:")
print(df.dtypes)

print("\n===== INVESTIGATING DATE CONVERSION =====")

raw_df = pd.read_csv("dataset/netflix_titles.csv")

raw_dates = raw_df["date_added"].astype("string").str.strip()

parsed_dates = pd.to_datetime(
    raw_dates,
    format="%B %d, %Y",
    errors="coerce"
)

failed_dates = raw_dates[
    raw_dates.notna() & parsed_dates.isna()
]

print("Original missing dates:", raw_df["date_added"].isnull().sum())
print("Dates that failed conversion:", len(failed_dates))

print("\nExamples of dates that failed conversion:")
print(failed_dates.head(30).to_string(index=False))