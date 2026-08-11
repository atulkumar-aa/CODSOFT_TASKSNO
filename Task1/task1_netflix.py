# ============================================================
# CODSOFT DATA ANALYTICS INTERNSHIP
# TASK 1 : DATA CLEANING & PREPROCESSING
# PROJECT : NETFLIX MOVIES & TV SHOWS DATASET
# ============================================================

# Import Libraries
import pandas as pd
import numpy as np

print("=" * 60)
print("CODSOFT TASK 1 - DATA CLEANING & PREPROCESSING")
print("=" * 60)

# ------------------------------------------------------------
# Step 1 : Load Dataset
# ------------------------------------------------------------

try:
    df = pd.read_csv("netflix_titles.csv")
    print("\n Dataset Loaded Successfully!")
except FileNotFoundError:
    print("\n Error: netflix_titles.csv not found.")
    print("Place the dataset in the same folder as this Python file.")
    exit()

# ------------------------------------------------------------
# Step 2 : Dataset Overview
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)

print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

print("\nShape of Dataset:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe(include="all"))

# ------------------------------------------------------------
# Step 3 : Check Missing Values
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

missing = df.isnull().sum()
print(missing)

print("\nTotal Missing Values:", missing.sum())

# ------------------------------------------------------------
# Step 4 : Check Duplicate Records
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DUPLICATE RECORDS")
print("=" * 60)

duplicates = df.duplicated().sum()
print("Duplicate Rows:", duplicates)

# Remove duplicate rows

df = df.drop_duplicates()

print("Duplicates Removed Successfully!")

# ------------------------------------------------------------
# Step 5 : Handle Missing Values
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("HANDLING MISSING VALUES")
print("=" * 60)

# Director

if 'director' in df.columns:
    df['director'] = df['director'].fillna("Unknown")

# Cast

if 'cast' in df.columns:
    df['cast'] = df['cast'].fillna("Not Available")

# Country

if 'country' in df.columns:
    df['country'] = df['country'].fillna(df['country'].mode()[0])

# Rating

if 'rating' in df.columns:
    df['rating'] = df['rating'].fillna(df['rating'].mode()[0])

# Date Added

if 'date_added' in df.columns:
    df['date_added'] = df['date_added'].fillna("Unknown")

# Duration

if 'duration' in df.columns:
    df['duration'] = df['duration'].fillna(df['duration'].mode()[0])

# ------------------------------------------------------------
# Step 6 : Convert Data Types
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATA TYPE CONVERSION")
print("=" * 60)

if 'date_added' in df.columns:
    df['date_added'] = pd.to_datetime(
        df['date_added'],
        errors='coerce'
    )

print(df.dtypes)

# ------------------------------------------------------------
# Step 7 : Check Missing Values Again
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("MISSING VALUES AFTER CLEANING")
print("=" * 60)

print(df.isnull().sum())

# ------------------------------------------------------------
# Step 8 : Check Final Dataset
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("FINAL DATASET")
print("=" * 60)

print("Final Shape :", df.shape)

print("\nFirst 5 Cleaned Rows:")
print(df.head())

# ------------------------------------------------------------
# Step 9 : Save Cleaned Dataset
# ------------------------------------------------------------

output_file = "netflix_cleaned.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Dataset Saved Successfully!")
print("File Name :", output_file)

# ------------------------------------------------------------
# Step 10 : Summary Report
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("SUMMARY REPORT")
print("=" * 60)

print(f"Original Columns : {len(df.columns)}")
print(f"Final Rows       : {len(df)}")
print(f"Duplicate Rows Removed : {duplicates}")
print(f"Remaining Missing Values : {df.isnull().sum().sum()}")

print("\nTask 1 Completed Successfully!")

print("=" * 60)
