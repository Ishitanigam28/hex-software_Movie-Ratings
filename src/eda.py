# src/eda.py

import pandas as pd
from src.config import CLEANED_CSV
from src.utils import load_csv, save_csv

def summary_stats(df):
    print("Rating summary:")
    print(df["rating"].describe())   # count, mean, std, min, max, quartiles
    # median
    median = df["rating"].median()
    mode = df["rating"].mode().tolist()
    print("Median:", median)
    print("Mode(s):", mode)
    return {"mean": df["rating"].mean(), "median": median, "mode": mode}

def top_movies(df, top_n=20, min_ratings=50):
    # find movie-level counts & average ratings
    movie_stats = df.groupby(["movie id", "movie title"]).agg(
        rating_count=("rating", "count"),
        rating_mean=("rating", "mean")
    ).reset_index()
    # filter movies with enough ratings for reliability
    popular = movie_stats[movie_stats["rating_count"] >= min_ratings]
    top = popular.sort_values("rating_mean", ascending=False).head(top_n)
    return top

def top_genres(df, top_n=10):
    g = df.groupby("genre").agg(
        rating_count=("rating", "count"),
        rating_mean=("rating", "mean")
    ).reset_index().sort_values("rating_mean", ascending=False)
    return g.head(top_n), g

def time_trends(df):
    # daily/annual trends
    daily = df.groupby("rating_date").agg(daily_avg=("rating", "mean"),
                                          daily_count=("rating", "count")).reset_index()
    yearly = df.groupby("rating_year").agg(yearly_avg=("rating", "mean"),
                                           yearly_count=("rating", "count")).reset_index()
    return daily, yearly

def main():
    df = load_csv(CLEANED_CSV)   # we assume cleaned data exists
    print("Loaded cleaned data:", len(df))
    stats = summary_stats(df)
    top = top_movies(df)
    top.to_csv("reports/top_movies.csv", index=False)
    g_top, g_all = top_genres(df)
    g_all.to_csv("reports/genre_stats.csv", index=False)
    daily, yearly = time_trends(df)
    daily.to_csv("reports/daily_trends.csv", index=False)
    yearly.to_csv("reports/yearly_trends.csv", index=False)
    print("Reports saved in reports/ directory")

if __name__ == "__main__":
    main()
