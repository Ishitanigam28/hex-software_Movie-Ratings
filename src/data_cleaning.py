import pandas as pd
from src.config import RAW_CSV, CLEANED_CSV
from src.utils import load_csv, save_csv


def basic_checks(df):
    print("\n----- BASIC CHECKS -----")
    print("Dtypes:\n", df.dtypes)
    print("\nNull counts:\n", df.isnull().sum())


def fix_types(df):
    print("\nFixing types...")

    # rating → float
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

    # release year → integer
    if "release year" in df.columns:
        df["release year"] = pd.to_numeric(df["release year"], errors="coerce").astype("Int64")

    # rating date → datetime
    if "rating date" in df.columns:
        df["rating date"] = pd.to_datetime(df["rating date"], errors="coerce")

    return df


def handle_missing(df):
    print("\nHandling missing values...")

    required_cols = ["movie title", "rating"]

    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"❌ Missing required column: {col}")

    # Drop rows with missing main fields
    df = df.dropna(subset=["movie title", "rating"])

    # Fill missing country
    if "country" in df.columns:
        df["country"] = df["country"].fillna("Unknown")

    return df


def deduplicate(df):
    print("\nRemoving duplicates...")
    before = len(df)
    df = df.drop_duplicates()
    print(f"Dropped {before - len(df)} duplicate rows.")
    return df


def create_features(df):

    print("Creating features...")

    # Clean movie title
    df["movie title"] = df["movie title"].astype(str).str.strip()

    # Extract release year (if available like "Movie Name (2019)")
    df["release_year"] = df["movie title"].str.extract(r"\((\d{4})\)").astype(float)

    # Extract month, year from rating date
    df["rating_year"] = df["rating date"].dt.year
    df["rating_month"] = df["rating date"].dt.month
    df["rating_day"] = df["rating date"].dt.day

    # Example: Create flag high rating
    df["high_rating_flag"] = df["rating"].apply(lambda x: 1 if x >= 4 else 0)

    print("Features created successfully.")
    return df



def pipeline(nrows=None):
    print("\n============================")
    print(" RUNNING DATA CLEANING...")
    print("============================")

    df = load_csv(RAW_CSV, nrows=nrows)

    basic_checks(df)
    df = fix_types(df)
    df = handle_missing(df)
    df = deduplicate(df)
    df = create_features(df)

    # Keep valid rating range
    df = df[(df["rating"] >= 1.0) & (df["rating"] <= 10.0)]

    save_csv(df, CLEANED_CSV)
    print("\nCleaned data saved to:", CLEANED_CSV)

    return df


if __name__ == "__main__":
    pipeline()
