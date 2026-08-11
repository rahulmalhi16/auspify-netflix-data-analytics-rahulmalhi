"""
Task 3 (Medium): Country-Wise Netflix Content Analysis
Auspify Technologies - Data Analysis Using Python Internship

Objective: Analyze Netflix content availability across different countries.

Workflow:
  Step 1: Extract and clean country information.
  Step 2: Calculate content count by country.
  Step 3: Identify top content-producing countries.
  Step 4: Create charts and rankings.
  Step 5: Generate business insights.
"""

import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = "netflix_cleaned.csv"
TOP_N = 10


def load_data(path):
    """Step 1: Load the cleaned dataset."""
    df = pd.read_csv(path)
    print(f"Loaded cleaned dataset: {df.shape[0]} rows")
    return df


def extract_country_data(df):
    """
    Step 1 (continued): Extract and clean country information.

    Note: In this dataset, most rows have a single country listed
    (unlike some Netflix datasets where multiple countries are
    comma-separated in one cell). We still handle the comma-separated
    case here so the script works correctly either way.
    """
    df = df.copy()
    df = df[df["country"] != "Unknown"]  # exclude rows with no country info

    # Split comma-separated countries into individual rows (if any exist)
    df["country"] = df["country"].str.split(",")
    df = df.explode("country")
    df["country"] = df["country"].str.strip()

    return df


def content_count_by_country(df):
    """Step 2: Calculate content count by country."""
    counts = df.groupby("country").size().sort_values(ascending=False)
    return counts


def top_countries(counts, top_n=TOP_N):
    """Step 3: Identify top content-producing countries."""
    return counts.head(top_n)


def create_charts(top_counts, movie_tv_split):
    """Step 4: Create charts and rankings."""
    # Chart 1: Top countries bar chart
    plt.figure(figsize=(10, 6))
    top_counts.sort_values().plot(kind="barh", color="#E50914")
    plt.title(f"Top {len(top_counts)} Countries by Netflix Content Count")
    plt.xlabel("Number of Titles")
    plt.ylabel("Country")
    plt.tight_layout()
    plt.savefig("top_countries_bar_chart.png", dpi=150)
    plt.close()
    print("Saved chart: top_countries_bar_chart.png")

    # Chart 2: Movie vs TV Show split for top countries
    movie_tv_split.plot(kind="bar", stacked=True, figsize=(10, 6),
                         color=["#E50914", "#221f1f"])
    plt.title("Movie vs TV Show Distribution (Top Countries)")
    plt.xlabel("Country")
    plt.ylabel("Number of Titles")
    plt.xticks(rotation=45, ha="right")
    plt.legend(title="Type")
    plt.tight_layout()
    plt.savefig("movie_vs_tvshow_by_country.png", dpi=150)
    plt.close()
    print("Saved chart: movie_vs_tvshow_by_country.png")


def generate_insights(counts, top_counts, df):
    """Step 5: Generate business insights."""
    total_titles = counts.sum()
    top_country = counts.index[0]
    top_country_count = counts.iloc[0]
    top_country_share = (top_country_count / total_titles) * 100

    insights = []
    insights.append(
        f"'{top_country}' produces the most Netflix content with "
        f"{top_country_count} titles ({top_country_share:.1f}% of all "
        f"country-tagged content)."
    )
    insights.append(
        f"The top {len(top_counts)} countries together account for "
        f"{(top_counts.sum() / total_titles) * 100:.1f}% of all content, "
        f"showing high geographic concentration in content production."
    )

    country_type = df.groupby(["country", "type"]).size().unstack(fill_value=0)
    if "TV Show" in country_type.columns and "Movie" in country_type.columns:
        top_country_types = country_type.loc[top_country]
        insights.append(
            f"In {top_country}, Movies ({top_country_types.get('Movie', 0)}) "
            f"vs TV Shows ({top_country_types.get('TV Show', 0)}) shows the "
            f"content mix for that market."
        )

    return insights


def main():
    print("=" * 55)
    print("   COUNTRY-WISE NETFLIX CONTENT ANALYSIS")
    print("=" * 55)

    df = load_data(INPUT_FILE)
    country_df = extract_country_data(df)

    counts = content_count_by_country(country_df)
    top_n_counts = top_countries(counts)

    print(f"\n--- Top {TOP_N} Content-Producing Countries ---")
    print(top_n_counts)

    # Build a Movie/TV Show split for the top countries for charting
    top_country_list = top_n_counts.index.tolist()
    subset = country_df[country_df["country"].isin(top_country_list)]
    movie_tv_split = subset.groupby(["country", "type"]).size().unstack(fill_value=0)
    movie_tv_split = movie_tv_split.loc[top_country_list]

    create_charts(top_n_counts, movie_tv_split)

    insights = generate_insights(counts, top_n_counts, country_df)
    print("\n--- Business Insights ---")
    for i, insight in enumerate(insights, start=1):
        print(f"{i}. {insight}")

    # Save the country ranking table for reporting
    top_n_counts.to_csv("top_countries_ranking.csv", header=["title_count"])
    print("\nSaved ranking table: top_countries_ranking.csv")


if __name__ == "__main__":
    main()
