# CodeAlpha Exploratory Data Analysis (`CodeAlpha_EDA`)

An Exploratory Data Analysis (EDA) script built in Python and `pandas` for the 2026 CodeAlpha Data Analytics Internship. It validates dataset integrity, detects numeric outliers using the Interquartile Range (IQR) method, summarizes catalog metrics by star rating, and evaluates linear correlation between price and rating.

## Overview
- **Input Dataset:** `scraped_dataset.csv` (60 catalog records across 4 fields: `title`, `price`, `rating`, `in_stock`).
- **Dual-Purpose Design:** Structured around clear diagnostic checks so the data validation and statistical summary patterns can be reused across downstream visualization and simulation/engine workflows.

## Key Analytical Checks
- **Schema & Data Types:** Verifies row/column counts (`60` rows $\times$ `4` columns) and column types (`object`, `float64`, `int64`, `bool`).
- **Data Quality & Deduplication:** Checks for missing values (`isnull().sum()`) and duplicate titles (`duplicated(subset=["title"]).sum()`).
- **Summary Statistics & IQR Outlier Detection:** Computes descriptive statistics (`.describe()`) and flags extreme price values outside `[Q1 - 1.5 * IQR, Q3 + 1.5 * IQR]`.
- **Rating Group Breakdown & Correlation:** Aggregates record count, mean price, median price, and stock count by `rating` (`1`–`5`), and computes the correlation between price and star rating.

## Sample Findings (60-Item Run)
- **Data Hygiene:** `0` missing values and `0` duplicate titles across all 60 records.
- **Price Distribution:** Mean price of `35.00` (median `33.48`, std `14.55`, min `12.84`, max `57.31`) with `0` IQR outliers detected.
- **Availability & Correlation:** All 60 items are in stock, and price shows virtually no linear correlation with star rating (`-0.0274`).

## Project Files
- `eda.py` — Data quality audit, outlier check, grouped rating summary, and correlation script.
- `scraped_dataset.csv` — Input dataset analyzed by `eda.py`.
- `README.md` — Documentation of analytical scope, findings, and usage.

## Setup & Usage
1. Install dependencies:
   ```bash
   pip install pandas
