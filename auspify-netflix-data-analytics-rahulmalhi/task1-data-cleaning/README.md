# Task 1 (Easy): Netflix Data Cleaning & Preparation

**Auspify Technologies – Data Analysis Using Python Internship**

## Description
Prepare and organize the Netflix dataset for business analytics and reporting.

## What This Script Does
1. **Import** – Loads the raw Netflix dataset (`Dataset.csv`) using Pandas.
2. **Missing Values** – Identifies both true NaN values and hidden placeholder
   values like `"Not Given"` or blank strings, then standardizes them all to
   `"Unknown"` for consistency.
3. **Duplicates & Formatting** – Removes exact duplicate rows and any
   duplicate titles (same title + type + release year), and trims stray
   whitespace from every text field.
4. **Standardization**:
   - `type` → consistently labeled as `Movie` or `TV Show`
   - `rating` → uppercase, consistent format (e.g. `TV-MA`, `PG-13`)
   - `country` → consistent title case (e.g. `united states` → `United States`)
   - `date_added` → converted to a proper date format
   - `release_year` → converted to a clean integer
5. **Export** – Saves the cleaned dataset to `netflix_cleaned.csv`.

## How to Run
```bash
pip install pandas
python data_cleaning.py
```

Make sure `Dataset.csv` is in the same folder as the script.

## Output
- `netflix_cleaned.csv` — the cleaned, analysis-ready dataset
- Console report showing missing-value counts and duplicates removed

## Dataset Summary
- **Raw dataset:** 8,790 rows × 10 columns
- **After cleaning:** 8,786 rows (4 duplicates removed)
- **Columns:** show_id, type, title, director, country, date_added,
  release_year, rating, duration, listed_in

## Skills Demonstrated
- Pandas Fundamentals
- Data Cleaning
- Data Preprocessing
- Data Quality Management

## Author
Rahul Malhi
