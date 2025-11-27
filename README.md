# Movie Ratings — End to End Analysis

## Overview
This project performs cleaning, EDA, visualization and produces report-ready files.

## Run locally
1. Create virtual env:
   python -m venv venv
   source venv/bin/activate    # mac/linux
   venv\Scripts\activate       # windows

2. Install:
   pip install -r requirements.txt

3. Ingest & clean:
   python src/data_ingest.py           # confirm load (optional)
   python src/data_cleaning.py         # produces data/movie_ratings_cleaned.csv

4. Run EDA & save reports:
   python src/eda.py

5. Generate visualizations:
   python src/visualization.py

Outputs are in `reports/` folder.
