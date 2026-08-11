"""
Task 4 (Medium): Trend Analysis by Release Year
Auspify Technologies - Data Analysis Using Python Internship

Objective: Analyze how Netflix content production has changed over time.

Workflow:
  Step 1: Organize content by release year.
  Step 2: Calculate yearly content releases.
  Step 3: Identify growth and decline trends.
  Step 4: Create trend visualizations.
  Step 5: Interpret business patterns.
"""

import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = "netflix_cleaned.csv"
MIN_YEAR = 2000  # focus on the modern streaming era for cleaner trend visuals


def load_data(path):
    """Step 1: Load the cleaned dataset."""
    df = pd.read_csv(path)
    print(f"Loaded cleaned dataset: {df.shape[0]} rows")
    return df


def organize_by_year(df):
    """Step 1 (continued): Organize content by release year."""
    df = df[df["release_year"] >= MIN_YEAR].copy()
    df = df.sort_values("release_year")
    return df


def yearly_content_releases(df):
    """Step 2: Calculate yearly content releases."""
    yearly_totals = df.groupby("release_year").size()
    yearly_by_type = df.groupby(["release_year", "type"]).size().unstack(fill_value=0)
    print("\n--- Yearly Content Releases (last 10 years) ---")
    print(yearly_totals.tail(10))
    return yearly_totals, yearly_by_type


def identify_trends(yearly_totals):
    """Step 3: Identify growth and decline trends."""
    peak_year = yearly_totals.idxmax()
    peak_count = yearly_totals.max()

    # Year-over-year percentage change
    pct_change = yearly_totals.pct_change() * 100

    # Find the biggest single-year growth and decline (excluding first year, which has NaN change)
    pct_change_valid = pct_change.dropna()
    growth_year = pct_change_valid.idxmax()
    growth_value = pct_change_valid.max()
    decline_year = pct_change_valid.idxmin()
    decline_value = pct_change_valid.min()

    print(f"\n--- Trend Identification ---")
    print(f"Peak release year: {peak_year} ({peak_count} titles)")
    print(f"Biggest YoY growth: {growth_year} ({growth_value:.1f}%)")
    print(f"Biggest YoY decline: {decline_year} ({decline_value:.1f}%)")

    return {
        "peak_year": peak_year,
        "peak_count": peak_count,
        "growth_year": growth_year,
        "growth_value": growth_value,
        "decline_year": decline_year,
        "decline_value": decline_value,
    }


def create_visualizations(yearly_totals, yearly_by_type):
    """Step 4: Create trend visualizations."""

    # Chart 1: Overall trend line
    plt.figure(figsize=(12, 6))
    plt.plot(yearly_totals.index, yearly_totals.values,
             marker="o", color="#E50914", linewidth=2)
    plt.title("Netflix Content Releases by Year")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("yearly_release_trend.png", dpi=150)
    plt.close()
    print("Saved chart: yearly_release_trend.png")

    # Chart 2: Movie vs TV Show trend over time (stacked area)
    plt.figure(figsize=(12, 6))
    plt.stackplot(
        yearly_by_type.index,
        yearly_by_type.get("Movie", 0),
        yearly_by_type.get("TV Show", 0),
        labels=["Movie", "TV Show"],
        colors=["#E50914", "#221f1f"],
        alpha=0.85,
    )
    plt.title("Movie vs TV Show Release Trend Over Time")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.legend(loc="upper left")
    plt.tight_layout()
    plt.savefig("movie_vs_tvshow_trend.png", dpi=150)
    plt.close()
    print("Saved chart: movie_vs_tvshow_trend.png")


def interpret_patterns(trend_info, yearly_totals):
    """Step 5: Interpret business patterns."""
    recent_5yr_avg = yearly_totals.tail(6).head(5).mean()  # excludes the most recent partial year
    early_5yr_avg = yearly_totals.head(5).mean()
    growth_multiple = round(recent_5yr_avg / early_5yr_avg, 1) if early_5yr_avg > 0 else None

    insights = [
        f"Content releases peaked in {trend_info['peak_year']} with "
        f"{trend_info['peak_count']} titles, reflecting Netflix's aggressive "
        f"content expansion phase.",
        f"The steepest single-year growth happened in "
        f"{trend_info['growth_year']} ({trend_info['growth_value']:.1f}% "
        f"increase), likely tied to Netflix's global expansion strategy.",
        f"Average annual output in the most recent well-recorded 5-year period "
        f"is roughly {growth_multiple}x what it was in the earliest years "
        f"of this dataset, showing sustained long-term content investment.",
        f"The decline after the peak year ({trend_info['decline_year']}, "
        f"{trend_info['decline_value']:.1f}%) may reflect a strategic shift "
        f"toward quality over quantity, licensing changes, or reporting lag "
        f"for very recent additions.",
    ]

    print("\n--- Business Pattern Interpretation ---")
    for i, insight in enumerate(insights, start=1):
        print(f"{i}. {insight}")

    return insights


def main():
    print("=" * 55)
    print("   TREND ANALYSIS BY RELEASE YEAR")
    print("=" * 55)

    df = load_data(INPUT_FILE)
    df = organize_by_year(df)

    yearly_totals, yearly_by_type = yearly_content_releases(df)
    trend_info = identify_trends(yearly_totals)
    create_visualizations(yearly_totals, yearly_by_type)
    interpret_patterns(trend_info, yearly_totals)

    yearly_totals.to_csv("yearly_release_counts.csv", header=["title_count"])
    print("\nSaved data table: yearly_release_counts.csv")


if __name__ == "__main__":
    main()
