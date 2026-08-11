# Task 2 (Easy): Content Type Analysis Dashboard

**Auspify Technologies – Data Analysis Using Python Internship**

## Description
Analyze the distribution of Movies and TV Shows available on Netflix.

## What This Script Does
1. **Load** – Loads the cleaned dataset from Task 1.
2. **Content Counts** – Calculates total Movies vs TV Shows.
3. **Visualizations**:
   - `content_type_pie_chart.png` — overall Movie vs TV Show split
   - `content_type_by_year_bar_chart.png` — type breakdown for the last 10 release years
4. **Proportions** – Compares percentage share of each content type.
5. **Findings** – Summarizes key takeaways.

## How to Run
```bash
pip install pandas matplotlib
python content_type_analysis.py
```
Make sure `netflix_cleaned.csv` (from Task 1) is in the same folder.

## Key Findings (from this dataset)
- **Movies dominate** the catalog: 6,123 titles (69.7%)
- **TV Shows**: 2,663 titles (30.3%)
- For every 1 TV Show, there are roughly **2.3 Movies**
- Total catalog: **8,786 titles**

## Output Files
- `content_type_pie_chart.png`
- `content_type_by_year_bar_chart.png`

## Skills Demonstrated
- Data Visualization
- Matplotlib
- Exploratory Data Analysis

## Author
Rahul Malhi
