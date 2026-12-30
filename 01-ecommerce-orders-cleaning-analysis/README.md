# E-commerce Orders: Data Cleaning & Sales Analysis

A portfolio project that turns a messy e-commerce order export into clean, analysis-ready data and clear business insights.

> Note: the dataset is realistic simulated data created for portfolio purposes. No real customer data is used.

## The problem
The raw export (1,238 rows) contained duplicate orders, three different date formats, inconsistent city/category capitalisation, prices stored as text (`"349 MAD"`), and missing emails — the kind of file a real shop exports from its system.

## What I did
- Removed duplicate `order_id` rows (38 duplicates)
- Standardised dates, city and category names
- Converted text prices to numbers and calculated revenue per order
- Kept missing emails blank instead of inventing data
- Built KPIs and a dashboard with Pandas + Matplotlib

## Key results
- **1,200 clean orders** (1,060 delivered/shipped)
- **369,772 MAD** revenue from valid orders
- **349 MAD** average order value
- **11.7%** cancelled or returned
- Top category: **Electronics** · Top city: **Casablanca** · Best month: **May 2026**

## Files
- `data/orders_messy.csv` — raw messy export
- `data/orders_cleaned.csv` — cleaned dataset
- `analysis.py` — reproducible cleaning + KPI script
- `dashboard.png` — visual summary
- `report.md` — insights and recommendations

## Tools
Python · Pandas · Matplotlib
