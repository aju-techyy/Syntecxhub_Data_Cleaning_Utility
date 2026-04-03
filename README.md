# Data Cleaning Utility

**Syntecxhub Data Science Internship — Week 1, Task 3**

A Python script that takes a deliberately messy dataset and cleans it
systematically, producing a cleaned CSV, a cleaned Excel file, and a
plain-text cleaning log.

## What it covers

1. **Missing values** — fills customer name and region with "Unknown",
   imputes sale amount with the column median, drops rows where the date
   is unrecoverable.
2. **Incorrect dtypes** — coerces sale_amount to numeric (non-numeric
   strings become NaN), parses order_date to datetime (bad strings
   become NaT).
3. **Duplicates** — removes exact duplicate rows.
4. **Column name standardization** — strips whitespace, lowercases,
   replaces spaces with underscores.

## Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install pandas openpyxl
```

## Run
```bash
python data_cleaner.py
```

## Output

| File | Description |
|---|---|
| `output/cleaned_dataset.csv` | Cleaned data as CSV |
| `output/cleaned_dataset.xlsx` | Cleaned data as Excel |
| `output/cleaning_log.txt` | Summary of all cleaning steps |

## Tools used

- Python 3
- pandas
- openpyxl
- NumPy