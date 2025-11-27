# src/config.py
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]   # project root
DATA_DIR = ROOT / "data"
RAW_CSV = DATA_DIR / "movie ratings.csv"
CLEANED_CSV = DATA_DIR / "movie ratings.csv"
