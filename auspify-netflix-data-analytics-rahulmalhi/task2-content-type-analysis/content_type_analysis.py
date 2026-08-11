"""
Task 2 (Easy): Content Type Analysis Dashboard
Auspify Technologies - Data Analysis Using Python Internship

Objective: Analyze the distribution of Movies and TV Shows available on Netflix.

Workflow:
  Step 1: Load the cleaned dataset.
  Step 2: Calculate the total number of Movies and TV Shows.
  Step 3: Create visualizations for content distribution.
  Step 4: Compare content proportions.
  Step 5: Summarize key findings.
"""

import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = "netflix_cleaned.csv"


def load_data(path):
    """Step 1: Load the cleaned dataset."""
    df = pd.read_csv(path)
    print(f"Loaded cleaned dataset: {df.shape[0]} rows")
    return df


def calculate_content_counts(df):
    """Step 2: Calculate the total number of Movies and TV Shows."""
    counts = df["type"].value_counts()
    print("\n--- Content Type Counts ---")
    print(counts)
    return counts


def create_visualizations(counts, df):
    """Step 3: Create visualizations for content distribution."""

    # Chart 1: Pie chart of overall Movie vs TV Show split
    plt.figure(figsize=(7, 7))
    plt.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        colors=["#E50914", "#221f1f"],
        startangle=90,
        explode=[0.03] * len(counts),
    )
    plt.title("Netflix Content Distribution: Movies vs TV Shows")
    plt.tight_layout()
    plt.savefig("content_type_pie_chart.png", dpi=150)
    plt.close()
    print("Saved chart: content_type_pie_chart.png")

    # Chart 2: Bar chart of content type counts by release year (last 10 years)
    recent = df[df["release_year"] >= df["release_year"].max() - 9]
    year_type = recent.groupby(["release_year", "type"]).size().unstack(fill_value=0)
    year_type.plot(kind="bar", figsize=(11, 6), color=["#E50914", "#221f1f"])
    plt.title("Movies vs TV Shows by Release Year (Last 10 Years)")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.legend(title="Type")
    plt.tight_layout()
    plt.savefig("content_type_by_year_bar_chart.png", dpi=150)
    plt.close()
    print("Saved chart: content_type_by_year_bar_chart.png")


def compare_proportions(counts):
    """Step 4: Compare content proportions."""
    total = counts.sum()
    proportions = (counts / total * 100).round(1)
    print("\n--- Content Proportions ---")
    for content_type, pct in proportions.items():
        print(f"  {content_type}: {pct}%")
    return proportions


def summarize_findings(counts, proportions):
    """Step 5: Summarize key findings."""
    dominant_type = counts.idxmax()
    dominant_pct = proportions[dominant_type]
    ratio = round(counts.max() / counts.min(), 2)

    findings = [
        f"'{dominant_type}' is the dominant content type on Netflix, "
        f"making up {dominant_pct}% of the catalog.",
        f"For every 1 {counts.idxmin()}, there are approximately {ratio} "
        f"{dominant_type}s available.",
        f"Total catalog size: {counts.sum()} titles "
        f"({counts.get('Movie', 0)} Movies, {counts.get('TV Show', 0)} TV Shows).",
    ]

    print("\n--- Key Findings ---")
    for i, finding in enumerate(findings, start=1):
        print(f"{i}. {finding}")

    return findings


def main():
    print("=" * 55)
    print("   CONTENT TYPE ANALYSIS DASHBOARD")
    print("=" * 55)

    df = load_data(INPUT_FILE)
    counts = calculate_content_counts(df)
    create_visualizations(counts, df)
    proportions = compare_proportions(counts)
    summarize_findings(counts, proportions)


if __name__ == "__main__":
    main()
