# src/visualization.py
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from src.config import CLEANED_CSV
from src.utils import load_csv

sns.set_style("darkgrid")  # no explicit color choices

def rating_distribution(df):
    plt.figure(figsize=(10, 6))
    sns.histplot(df["rating"], bins=18, kde=True)
    plt.title("Distribution of Movie Ratings")
    plt.xlabel("rating")
    plt.ylabel("Count")
    plt.savefig("reports/rating_histogram.png", dpi=150)
    plt.close()

def rating_boxplot_by_genre(df):
    plt.figure(figsize=(14, 8))
    # to avoid clutter, pick top 8 genres by count
    top_genres = df["genre"].value_counts().nlargest(8).index
    sns.boxplot(x="genre", y="rating", data=df[df["genre"].isin(top_genres)])
    plt.title("rating Distribution by genre (Top Genres)")
    plt.xlabel("genre")
    plt.ylabel("rating")
    plt.xticks(rotation=45)
    plt.savefig("reports/boxplot_genre.png", dpi=150)
    plt.close()

def top_movies_bar(df, top_n=15):
    movie_stats = df.groupby("movie title").agg(
        rating_count=("rating", "count"),
        rating_mean=("rating", "mean")
    ).reset_index()
    popular = movie_stats.sort_values("rating_count", ascending=False).head(top_n)
    plt.figure(figsize=(12,6))
    sns.barplot(x="rating_count", y="movie title", data=popular)
    plt.title("Top Rated by Count (Most rated movies)")
    plt.savefig("reports/top_movies_bar.png", dpi=150)
    plt.close()

def country_rating_map_prep(df):
    c = df.groupby("country").agg(
        avg_rating=("rating", "mean"),
        count=("rating", "count")
    ).reset_index()

    c.to_csv("reports/country_rating_summary.csv", index=False)

def main():
    df = load_csv(CLEANED_CSV)
    rating_distribution(df)
    rating_boxplot_by_genre(df)
    top_movies_bar(df)
    country_rating_map_prep(df)
    print("Visualizations & map-ready CSV saved in reports/")

if __name__ == "__main__":
    main()