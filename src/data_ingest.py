# src/data_ingest.py
from src.config import RAW_CSV
from src.utils import load_csv

def main(nrows=None):
    """Load raw CSV and print basic info."""
    df = load_csv(RAW_CSV, nrows=nrows)
    print("Rows:", len(df))
    print("Columns:", df.columns.tolist())
    print(df.head().T)   # transpose for readable print

if __name__ == "__main__":
    main()
