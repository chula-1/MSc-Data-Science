# Unit 5: Data Cleaning and Automating Data Collections
# University of Essex Online
# MSc Data Science
# Module: Deciphering Big Data
# Author: Kgwerano Chula

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Define project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "Data"
OUTPUT_DIR = BASE_DIR / "Output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load the original dataset
file_path = DATA_DIR / "ebola_2014_2016_raw.csv"
df = pd.read_csv(file_path)

# Initial dataset investigation
print("=" * 65)
print("UNIT 5: EBOLA DATA INVESTIGATION")
print("=" * 65)

print("\n1. Dataset Dimensions")
print(f"Number of rows: {df.shape[0]:,}")
print(f"Number of columns: {df.shape[1]}")

print("\n2. First Five Records")
print(df.head().to_string(index=False))

print("\n3. Column Names")
print(df.columns.tolist())

print("\n4. Dataset Information")
df.info()

print("\n5. Missing Values")
print(df.isnull().sum())

print("\n6. Duplicate Records")
print(f"Total duplicates: {df.duplicated().sum()}")

print("\n7. Unique Values")
print(df.nunique())

print("\n8. Countries Represented")
print(sorted(df["Country"].dropna().unique()))

print("\n9. Numerical Summary")
print(df.describe())

print("\n" + "=" * 65)
print("INITIAL DATA INVESTIGATION COMPLETED")
print("=" * 65)

# AUTOMATED DATA CLEANING AND TRANSFORMATION

print("\n" + "=" * 65)
print("AUTOMATED DATA CLEANING AND TRANSFORMATION")
print("=" * 65)

# Preserve the original dataset
cleaned_df = df.copy()

# 1. Standardise column names
cleaned_df.columns = cleaned_df.columns.str.strip().str.lower()

# 2. Remove unnecessary whitespace
for column in ["indicator", "country"]:
    cleaned_df[column] = cleaned_df[column].str.strip()
    cleaned_df[column] = cleaned_df[column].replace("", pd.NA)

# 3. Convert dates into datetime format
cleaned_df["date"] = pd.to_datetime(
    cleaned_df["date"],
    errors="coerce"
)

# 4. Validate numerical values
cleaned_df["value"] = pd.to_numeric(
    cleaned_df["value"],
    errors="coerce"
)

# 5. Identify invalid records
invalid_mask = (
    cleaned_df.isnull().any(axis=1)
    | ~np.isfinite(cleaned_df["value"])
    | (cleaned_df["value"] < 0)
)

invalid_records = cleaned_df[invalid_mask].copy()

print("\n1. Invalid Records")
print(f"Invalid records identified: {len(invalid_records)}")

invalid_records.to_csv(
    OUTPUT_DIR / "invalid_records.csv",
    index=False
)

# Remove invalid records from analytical dataset
cleaned_df = cleaned_df[~invalid_mask].copy()

# 6. Remove exact duplicate records
duplicates = cleaned_df.duplicated().sum()

cleaned_df = cleaned_df.drop_duplicates()

print("\n2. Duplicate Records")
print(f"Duplicates removed: {duplicates}")

# 7. Investigate inconsistent country labels
print("\n3. Country Label Investigation")

country_counts = cleaned_df["country"].value_counts()

print(country_counts)

country_counts.to_csv(
    OUTPUT_DIR / "country_label_summary.csv",
    header=["record_count"]
)

# Preserve numbered country labels for further investigation
numbered_labels = cleaned_df[
    cleaned_df["country"].str.contains(
        r"\s\d+$",
        regex=True,
        na=False
    )
]

print("\nNumbered country labels:")
print(numbered_labels["country"].value_counts())

numbered_labels.to_csv(
    OUTPUT_DIR / "country_labels_for_review.csv",
    index=False
)

# 8. Identify potentially conflicting observations
conflicts = cleaned_df[
    cleaned_df.duplicated(
        subset=["indicator", "country", "date"],
        keep=False
    )
]

print("\n4. Potentially Conflicting Observations")
print(f"Records requiring review: {len(conflicts)}")

conflicts.to_csv(
    OUTPUT_DIR / "conflicting_observations.csv",
    index=False
)

# 9. Sort the dataset chronologically
cleaned_df = cleaned_df.sort_values(
    by=["country", "indicator", "date"]
).reset_index(drop=True)

# 10. Final data quality assessment
print("\n5. Final Data Quality Assessment")

quality_report = pd.DataFrame({
    "Metric": [
        "Original records",
        "Cleaned records",
        "Invalid records removed",
        "Duplicate records removed",
        "Remaining missing values",
        "Remaining exact duplicates",
        "Unique country labels",
        "Unique indicators",
        "Numbered country label records",
        "Potentially conflicting records"
    ],
    "Result": [
        len(df),
        len(cleaned_df),
        len(invalid_records),
        duplicates,
        cleaned_df.isnull().sum().sum(),
        cleaned_df.duplicated().sum(),
        cleaned_df["country"].nunique(),
        cleaned_df["indicator"].nunique(),
        len(numbered_labels),
        len(conflicts)
    ]
})

print(quality_report.to_string(index=False))

# 11. Export the cleaned dataset
cleaned_df.to_csv(
    OUTPUT_DIR / "ebola_cleaned.csv",
    index=False
)

# 12. Export the data quality report
quality_report.to_csv(
    OUTPUT_DIR / "data_quality_report.csv",
    index=False
)

print("\n6. Final Dataset Information")
cleaned_df.info()

print("\n" + "=" * 65)
print("AUTOMATED DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 65)

print(f"\nOutput files saved to: {OUTPUT_DIR}")