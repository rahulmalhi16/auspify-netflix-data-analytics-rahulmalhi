"""
Task 1 (Easy): Netflix Data Cleaning & Preparation
Auspify Technologies - Data Analysis Using Python Internship

Objective: Prepare and organize the Netflix dataset for business
analytics and reporting.

Workflow:
  Step 1: Import the dataset using Python and Pandas.
  Step 2: Identify and handle missing values.
  Step 3: Remove duplicate records and formatting inconsistencies.
  Step 4: Standardize columns such as Country, Rating, and Type.
  Step 5: Export the cleaned dataset for analysis.
"""

import pandas as pd

INPUT_FILE = "Dataset.csv"
OUTPUT_FILE = "netflix_cleaned.csv"


def load_data(path):
    """Step 1: Import the dataset using Pandas."""
    df = pd.read_csv(path)
    print(f"Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns")
    return df


def explore_missing_values(df):
    """Step 2a: Identify missing values (including hidden placeholders)."""
    print("\n--- Missing Value Report ---")

    # True nulls (NaN)
    true_nulls = df.isnull().sum()
    print("True NaN values per column:")
    print(true_nulls[true_nulls > 0] if true_nulls.sum() > 0 else "None found")

    # Hidden placeholders like "Not Given", blank strings, "Unknown"
    placeholder_values = ["not given", "unknown", "n/a", "na", ""]
    print("\nPlaceholder 'missing' values per column:")
    text_columns = [c for c in df.columns if df[c].dtype == object or df[c].dtype.name in ("string", "str")]
    for col in text_columns:
        count = df[col].astype(str).str.strip().str.lower().isin(placeholder_values).sum()
        if count > 0:
            print(f"  {col}: {count}")


def handle_missing_values(df):
    """Step 2b: Handle missing values by standardizing placeholders."""
    df = df.copy()

    # Trim whitespace on all text columns first
    text_cols = [c for c in df.columns if df[c].dtype == object or df[c].dtype.name in ("string", "str")]
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()

    # Replace known placeholder text with a consistent "Unknown" label
    placeholder_values = ["not given", "n/a", "na", "nan", ""]
    for col in text_cols:
        df[col] = df[col].apply(
            lambda x: "Unknown" if x.lower() in placeholder_values else x
        )

    # Fill any remaining true NaNs with "Unknown" for text columns
    df[text_cols] = df[text_cols].fillna("Unknown")

    return df


def remove_duplicates_and_fix_formatting(df):
    """Step 3: Remove duplicate records and fix formatting inconsistencies."""
    df = df.copy()

    before = len(df)
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset=["title", "type", "release_year"], keep="first")
    after = len(df)
    print(f"\nRemoved {before - after} duplicate record(s).")

    return df


def standardize_columns(df):
    """Step 4: Standardize Country, Rating, Type, and date columns."""
    df = df.copy()

    # Standardize "type" to consistent labels (Movie / TV Show)
    type_map = {"movie": "Movie", "tv show": "TV Show"}
    df["type"] = df["type"].str.strip().str.lower().map(type_map).fillna(df["type"])

    # Standardize rating to uppercase (e.g. tv-ma -> TV-MA)
    df["rating"] = df["rating"].str.strip().str.upper()

    # Standardize country to title case for consistency
    df["country"] = df["country"].apply(
        lambda x: x if x == "Unknown" else x.title()
    )

    # Convert date_added to a proper datetime type
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

    # Ensure release_year is an integer
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce").astype("Int64")

    return df


def export_data(df, path):
    """Step 5: Export the cleaned dataset."""
    df.to_csv(path, index=False)
    print(f"\nCleaned dataset exported to '{path}'")
    print(f"Final shape: {df.shape[0]} rows, {df.shape[1]} columns")


def main():
    print("=" * 55)
    print("   NETFLIX DATA CLEANING & PREPARATION")
    print("=" * 55)

    df = load_data(INPUT_FILE)
    explore_missing_values(df)

    df = handle_missing_values(df)
    df = remove_duplicates_and_fix_formatting(df)
    df = standardize_columns(df)

    print("\n--- Cleaned Data Preview ---")
    print(df.head())

    export_data(df, OUTPUT_FILE)


if __name__ == "__main__":
    main()
