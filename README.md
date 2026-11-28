# Duka Sales Exploration and Agent Network Clean-Up

**Repository:** `plp-da-a3-duka-sales-and-agent-cleanup`

**Role:** Junior Data Analyst — Nairobi Analytics Consultancy

# Project Overview

This repository delivers two client engagements completed for the Week 3 Data Analytics assignment:

1. **Engagement 1 — Duka Electronics Half-Year Sales Exploration (`duka_sales_exploration.ipynb` & `excel/duka_branch_summary.xlsx`):**

   An exploratory data analysis (EDA) of 1,000 half-year retail orders (January–June 2026) across five Kenyan branches (Nairobi, Mombasa, Nakuru, Kisumu, and Eldoret) and three sales channels (In-store, Online, and Phone order). Includes Pandas aggregations, filtered CSV exports, and a reconciled Excel/Google Sheets workbook using `SUMIFS`, `XLOOKUP`, and channel cross-tabulations.

2. **Engagement 2 — Mobile Money Agent Network Data Audit & Cleaning Pipeline (`cleaning_pipeline.py` & `agent_cleanup.ipynb`):**

   A systematic data-quality audit across the six data quality dimensions (Uniqueness, Consistency, Validity, Completeness, Accuracy, and Referential Integrity) paired with a reusable, modular cleaning function (`clean_agent_data(txns, agents)`) that standardizes transaction types, parses mixed date formats, imputes and flags missing amounts, flags IQR outliers, and merges transaction records with the agent register.

## Repository Structure

```
plp-da-a3-duka-sales-and-agent-cleanup/
├── README.md
├── requirements.txt
├── generate_data.py
├── duka_sales_exploration.ipynb
├── cleaning_pipeline.py
├── agent_cleanup.ipynb
├── duka_branch_summary.xlsx
└── outputs/
    ├── premium_online_coast_capital.csv
    └── agent_transactions_clean.csv

```

> **Note:** Raw generated CSVs (`duka_sales.csv`, `agents.csv`, and `agent_transactions.csv`) are intentionally excluded from version control and regenerated via `generate_data.py`.

## How to Regenerate Data & Run the Notebooks

### 1. Environment Setup

Install the required Python libraries listed in `requirements.txt`:

```
pip install -r requirements.txt

```

### 2. Regenerate the Raw Datasets

Run `generate_data.py` from the repository root to reproduce the exact cohort datasets using fixed random seeds (`2026` for Duka Electronics and `44` for the Mobile Money Agent network):

```
python generate_data.py

```

This creates `duka_sales.csv`, `agents.csv`, and `agent_transactions.csv` in the working directory.

### 3. Run the Jupyter Notebooks

Launch Jupyter Notebook or JupyterLab and execute each notebook from top to bottom (**Kernel → Restart & Run All**):

1. **`duka_sales_exploration.ipynb`** — Performs the Duka Electronics inspection, feature engineering, Tasks 3–7 business analysis, exports `outputs/premium_online_coast_capital.csv`, and verifies that `excel/duka_branch_summary.xlsx` matches Pandas totals (`KES 71,792,500`).

2. **`agent_cleanup.ipynb`** — Audits the raw mobile money extract, imports `clean_agent_data()` from `cleaning_pipeline.py`, validates post-merge row counts, generates county and weekly summaries, exports `outputs/agent_transactions_clean.csv`, and presents the six-dimension Data Quality Report.

## Duka Electronics — Executive Summary

* Duka Electronics generated **KES 71,792,500** in total revenue across **1,000** orders during the first half of 2026 (January–June).

* **Nairobi** leads all branches with **KES 26,106,100** across **376** orders, while **Eldoret** ranks fifth at **KES 8,844,200** across **117** orders.

* **Laptop** is the top revenue generator at **KES 41,535,000** from **639** units sold, whereas **Tablet** leads volume at **691** units sold (**KES 19,348,000** in revenue).

* Monthly revenue peaks in **April** at **KES 13,518,300** and hits a low in **June** at **KES 10,903,400**, a **23.98%** difference.

* **Premium** **Online** orders in **Nairobi** and **Mombasa** account for **83** orders and **KES 10,218,000** in revenue.

## Mobile Money Agent Network — Before-and-After Row Count

| Dataset Stage | Row Count | Notes | 
| ----- | ----- | ----- | 
| **Raw `agent_transactions.csv` (Before Cleaning)** | **612** | 600 base transactions plus 12 injected exact duplicate records (`seed=44`). | 
| **Cleaned `agent_transactions_clean.csv` (After Cleaning)** | **600** | 12 exact duplicate `txn_id` rows removed; missing amounts (20 rows), IQR outliers (5 `KES 250,000` rows), and unknown agents (8 `AG099` rows) retained and flagged for audit traceability. | 
