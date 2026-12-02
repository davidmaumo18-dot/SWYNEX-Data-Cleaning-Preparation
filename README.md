# SWYNEX Data Cleaning & Preparation

Cleaning the UCI Online Retail dataset (UK online retailer, Dec 2010 – Dec 2011) with Python (pandas).
Source: https://archive.ics.uci.edu/dataset/352/online+retail

## Summary
| | Before | After |
|---|---|---|
| Rows | 541,909 | 522,712 |
| Columns | 8 | 11 |
| Missing values | 136,534 | 0 |
| Duplicate rows | 5,268 | 0 |

## Issues found and how I fixed them
- **Data types:** CustomerID was a float (17850.0) and InvoiceNo/StockCode were mixed. Converted to text.
- **Missing Description (1,454):** all had a price of 0 and no customer, so they were stock adjustments. Dropped.
- **Missing CustomerID (135,080):** real guest sales. Kept, filled with "UNKNOWN", and flagged in `CustomerID_missing`.
- **Duplicates (5,268):** identical rows (same invoice, item and timestamp). Dropped.
- **Cancellations (9,251):** invoices starting with "C". Moved to a separate file.
- **Invalid values:** removed rows with Quantity ≤ 0 or UnitPrice ≤ 0.
- **Non-product codes:** removed POST, DOT, M, D, S, AMAZONFEE, CRUK, etc.
- **Inconsistent text:** trimmed spaces and standardised Description to uppercase.
- **New column:** `TotalPrice = Quantity × UnitPrice`.

## Files
- `SWYNEX Cleaning.ipynb`: full cleaning code with outputs
- `SWYNEX Cleaning.py`: the same code as a script
- `online_retail_clean_sample.csv`: first 10,000 rows of the cleaned data
- `online_retail_clean.zip`: full cleaned dataset (522,712 rows)

The raw file is not included because of its size. Download it from the UCI link above.
## Assumptions
- Identical rows are treated as duplicate entries.
- Guest checkouts are kept because they are real revenue.

## Tools
Python, pandas, Jupyter Notebook
