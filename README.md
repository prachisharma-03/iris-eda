# Iris Dataset Exploratory Data Analysis (EDA)

A simple Python project that performs basic exploratory data analysis on the Iris dataset using `pandas` and `matplotlib`.

## Overview
This script loads `IRIS.csv`, selects a numeric column, calculates key summary statistics, checks for outliers using the IQR rule, and plots a side-by-side histogram and boxplot.

## Metrics & Visualization Included
- **Central Tendency:** Mean and Median
- **Spread:** Sample Standard Deviation (`ddof=1`) and Population Standard Deviation (`ddof=0`)
- **Outlier Detection:** Interquartile Range (`IQR = Q3 - Q1`) with lower (`Q1 - 1.5 * IQR`) and upper (`Q3 + 1.5 * IQR`) fences
- **Charts:** Side-by-side Histogram (with Mean and Median lines) and Boxplot (highlighting outliers)

## Project Files
- `eda.py` — Main Python script for statistical calculations and plotting
- `IRIS.csv` — Iris dataset
- `iris_eda.png` — Saved histogram and boxplot image (generated when `eda.py` runs)
- `README.md` — Project documentation

## How to Run
1. Keep `eda.py`, `IRIS.csv`, and `README.md` in the same folder.
2. Run the script:
   ```bash
   python eda.py
