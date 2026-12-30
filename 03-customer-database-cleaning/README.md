# Customer Database: Cleaning & Quality Report

A portfolio project that turns a messy CRM/customer export into a clean, marketing-ready database.

> Note: realistic simulated data created for portfolio purposes. No real customer data is used.

## The problem
The raw export (2,085 rows) contained duplicate customers, names/emails in mixed case, missing and invalid emails, phone numbers in four different formats (+212, 00212, dashes, local), and amounts stored as text.

## What I did
- Removed 85 duplicate customer rows
- Standardised names, cities and signup dates
- Validated emails; invalid/missing ones flagged and blanked, never invented
- Normalised all phone numbers to one local format (0XXXXXXXXX)
- Built a data-quality dashboard: customers by city, signups over time, contact quality, top customers

## Key results
- **2,000 clean customers**
- **1,843 valid emails (92.2%)**, 157 missing/invalid flagged for re-collection
- **1,910 valid phone numbers (95.5%)** in one consistent format
- Top city: **Casablanca** (582 customers)

## Files
- `data/customers_messy.csv` — raw messy export
- `data/customers_cleaned.csv` — cleaned database
- `analysis.py` — reproducible cleaning script
- `dashboard.png` — visual quality report

## Tools
Python · Pandas · Matplotlib
