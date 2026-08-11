# Task 3 (Medium): Country-Wise Netflix Content Analysis

**Auspify Technologies – Data Analysis Using Python Internship**

## Description
Analyze Netflix content availability across different countries.

## What This Script Does
1. **Extract Country Data** – Loads the cleaned dataset and removes rows
   with no country info. Handles comma-separated multi-country entries by
   splitting them into individual rows (so each title is counted once per
   country it's associated with).
2. **Content Count by Country** – Groups content by country and counts
   how many titles each country has.
3. **Top Countries** – Identifies the top 10 content-producing countries.
4. **Charts** – Generates two visualizations:
   - `top_countries_bar_chart.png` — horizontal bar chart of top 10 countries
   - `movie_vs_tvshow_by_country.png` — stacked bar chart comparing Movie vs
     TV Show counts for the top countries
5. **Business Insights** – Prints out key takeaways (market share,
   concentration, and content-mix findings).

## How to Run
```bash
pip install pandas matplotlib
python country_analysis.py
```

Make sure `netflix_cleaned.csv` (output from Task 1) is in the same folder.

## Key Findings (from this dataset)
- **United States** leads with 3,240 titles (38.1% of all country-tagged content)
- The **top 10 countries** account for 78.0% of all Netflix content —
  showing high geographic concentration
- In the US specifically, **Movies (2,395)** significantly outnumber
  **TV Shows (845)**

## Output Files
- `top_countries_ranking.csv` — ranked table of top 10 countries by title count
- `top_countries_bar_chart.png` — visualization
- `movie_vs_tvshow_by_country.png` — visualization

## Skills Demonstrated
- GroupBy Operations
- Data Aggregation
- Business Analytics
- Visualization Techniques

## Author
Rahul Malhi
