# Task 4 (Medium): Trend Analysis by Release Year

**Auspify Technologies – Data Analysis Using Python Internship**

## Description
Analyze how Netflix content production has changed over time.

## What This Script Does
1. **Organize** – Groups content by release year (2000 onward, for a
   cleaner modern-era trend).
2. **Yearly Releases** – Calculates title counts per year, split by type.
3. **Trend Identification** – Finds the peak year, and the biggest
   year-over-year growth and decline.
4. **Visualizations**:
   - `yearly_release_trend.png` — overall release trend line
   - `movie_vs_tvshow_trend.png` — stacked area chart of Movie vs TV Show
     releases over time
5. **Business Interpretation** – Explains what the trends likely mean.

## How to Run
```bash
pip install pandas matplotlib
python trend_analysis.py
```
Make sure `netflix_cleaned.csv` (from Task 1) is in the same folder.

## Key Findings (from this dataset)
- **Peak release year: 2018** — 1,144 titles
- **Biggest single-year growth: 2016** (+62.3%) — likely tied to Netflix's
  global expansion
- **Biggest single-year decline: 2021** (−37.9%) — may reflect a strategic
  shift or incomplete/lagging data for the most recent year
- Recent 5-year average output is roughly **19.8x** the earliest years in
  the dataset — showing massive long-term content investment

## Output Files
- `yearly_release_trend.png`
- `movie_vs_tvshow_trend.png`
- `yearly_release_counts.csv`

## Skills Demonstrated
- Time Series Analysis
- Trend Identification
- Data Interpretation
- Reporting

## Author
Rahul Malhi
