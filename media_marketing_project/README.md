# Web2-to-Web3 Marketing Attribution Pipeline

## Project Overview
This project simulates a modern AdTech data pipeline for **SmartMedia Technologies**. It tracks the user journey from traditional Web2 advertising (Google, Facebook, Amazon) to Web3 engagement metrics (Wallet Connections and Token Claims).

The goal is to provide **AdOps** and **Account Management** teams with actionable insights into campaign efficiency and conversion performance.

## Tech Stack
* **Language:** Python 3.x (Pandas, NumPy)
* **Database:** SQL (SQLite)
* **Visualization:** Tableau
* **Workflow:** ETL (Extract, Transform, Load)

## Key Features & Metrics
- **Automated Data Cleaning:** Normalizes inconsistent channel naming and handles datetime formatting.
- **CPWC (Cost Per Wallet Connect):** Measures spend efficiency for Web3 onboarding.
- **Token Claim Rate:** Tracks the conversion percentage of connected wallets to active participants.
- **SQL Reporting:** Includes professional-grade queries for attribution mapping and monthly performance trends.

## How to Run
1. Run `generate_data.py` to create the raw marketing dataset.
2. Run `analysis.py` to clean the data and calculate KPIs.
3. Run `run_sql_reports.py` to populate the SQLite database and generate summary reports.
4. Open `cleaned_smartmedia_data.csv` in Tableau to view the performance dashboard.
