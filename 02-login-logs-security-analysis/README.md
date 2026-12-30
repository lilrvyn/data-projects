# Login Logs: Data Cleaning & Security Analysis

A portfolio project that cleans messy authentication logs and detects brute-force login patterns — connecting data analysis (Python/Pandas) with cybersecurity.

> Note: the dataset is realistic simulated data created for portfolio purposes. No real user data is used.

## The problem
The raw log export (3,262 rows) contained duplicate events, two timestamp formats, and inconsistent capitalisation in status and country fields.

## What I did
- Removed duplicate log events and standardised timestamps/status/country
- Measured the failed-login rate and its pattern by hour and country
- Flagged IPs with **20+ failed attempts** against one account as suspicious
- Produced a dashboard, a suspicious-IP list and security recommendations

## Key results
- **3,202 clean login events**, **690 failed (21.5%)**
- **3 suspicious IPs** flagged for brute-force behaviour
- Worst offender: **185.220.14.7** with **75 failed attempts** against `admin`
- Attacks concentrate in night hours (00:00–05:00), outside normal user activity

## Files
- `data/login_logs_messy.csv` — raw messy logs
- `data/login_logs_cleaned.csv` — cleaned logs
- `analysis.py` — reproducible cleaning + detection script
- `suspicious_ips.csv` — flagged IPs
- `dashboard.png` — visual summary
- `report.md` — findings and recommendations

## Tools
Python · Pandas · Matplotlib
