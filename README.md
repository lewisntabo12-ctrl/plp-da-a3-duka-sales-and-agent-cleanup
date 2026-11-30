# Duka Sales Exploration and Agent Network Clean-Up

**Repository:** `plp-da-a3-duka-sales-and-agent-cleanup`

**Role:** Junior Data Analyst — Nairobi Analytics Consultancy

## Project Overview

This repository delivers two client engagements completed for the Week 3 Data Analytics assignment:

1. **Engagement 1 — Duka Electronics Half-Year Sales Exploration (`duka_sales_exploration.ipynb` & `excel/duka_branch_summary.xlsx`):**
   An exploratory data analysis (EDA) of 1,000 half-year retail orders (January–June 2026) across five Kenyan branches (Nairobi, Mombasa, Nakuru, Kisumu, and Eldoret) and three sales channels (In-store, Online, and Phone order). Includes Pandas aggregations, filtered CSV exports (`outputs/premium_online_coast_capital.csv`), and a reconciled Excel/Google Sheets workbook using `SUMIFS`, `XLOOKUP`, and channel cross-tabulations.

2. **Engagement 2 — Mobile Money Agent Network Data Audit & Cleaning Pipeline (`cleaning_pipeline.py` & `agent_cleanup.ipynb`):**
   A systematic data-quality audit paired with a modular cleaning pipeline (`run_pipeline()`) that deduplicates records, normalizes transaction types and mixed date strings, imputes and flags missing amounts, flags IQR and extreme outliers, validates referential integrity against `agents.csv`, and documents governance under the Kenya Data Protection Act (2019).

## Repository Structure

```
plp-da-a3-duka-sales-and-agent-cleanup/
├── README.md
├── requirements.txt
├── generate_data.py
├── duka_sales_exploration.ipynb
├── cleaning_pipeline.py
├── agent_cleanup.ipynb
├── excel/
│   └── duka_branch_summary.xlsx
└── outputs/
    ├── premium_online_coast_capital.csv
    ├── cleaned_agent_transactions.csv
    └── quarantined_orphan_transactions.csv

```

> **Note:** Raw generated CSVs (`duka_sales.csv`, `agents.csv`, and `agent_transactions.csv`) are intentionally excluded from version control and can be regenerated via `generate_data.py`.

## How to Regenerate Data & Run the Pipelines

### 1. Environment Setup

Install the required Python libraries listed in `requirements.txt`:

```
pip install -r requirements.txt

```

### 2. Regenerate the Raw Datasets

Run `generate_data.py` from the repository root to reproduce the exact cohort datasets:

```
python generate_data.py

```

### 3. Run the Cleaning Script & Jupyter Notebooks

1. **Run the Mobile-Money Cleaning Pipeline (`cleaning_pipeline.py`):**

   ```
   python cleaning_pipeline.py
   
   ```

   Generates `outputs/cleaned_agent_transactions.csv` (593 verified rows) and `outputs/quarantined_orphan_transactions.csv` (7 orphan `AG099` rows).

2. **Execute Both Notebooks (`Kernel -> Restart & Run All`):**

   * **`duka_sales_exploration.ipynb`** — Performs the Duka Electronics EDA, exports `outputs/premium_online_coast_capital.csv`, and reconciles `excel/duka_branch_summary.xlsx` against Pandas totals (`KES 71,792,500`).

   * **`agent_cleanup.ipynb`** — Audits the raw mobile-money ledger, executes `run_pipeline()`, displays county and transaction-type summaries, and presents the Data Quality Report and Privacy & Governance statement.

## Engagement 1 — Duka Electronics Executive Summary

* Duka Electronics generated **KES 71,792,500** in total revenue across **1,000** orders during the first half of 2026 (January–June).

* **Nairobi** leads all branches with **KES 26,106,100** across **376** orders, followed by **Mombasa** (**KES 14,003,700**, 186 orders), **Nakuru** (**KES 11,970,400**, 162 orders), **Kisumu** (**KES 10,868,100**, 159 orders), and **Eldoret** (**KES 8,844,200**, 117 orders).

* **Laptop** is the top revenue generator at **KES 41,535,000** from **639** units sold, whereas **Tablet** leads volume at **691** units sold (**KES 19,348,000** in revenue).

* Monthly revenue peaks in **April** at **KES 13,518,300** and hits a low in **June** at **KES 10,903,400**, a **23.98%** difference.

* **Premium** **Online** orders (`unit_price >= KES 28,000`) in **Nairobi** and **Mombasa** account for **83** orders and **KES 10,218,000** in revenue.

## Engagement 2 — Mobile-Money Agent Network Row-Count & Quality Summary

| Dataset Stage | Row Count | Cleaning & Audit Notes | 
| ----- | ----- | ----- | 
| **Raw `agent_transactions.csv`** | **612** | Initial transaction extract alongside 20 registered agents in `agents.csv`. | 
| **After Deduplication** | **600** | Removed **11** exact duplicate rows and **1** conflicting duplicate `txn_id` (`TX00405`). | 
| **Cleaned `cleaned_agent_transactions.csv`** | **593** | Quarantined **7** orphan transactions tied to unregistered `AG099` (`outputs/quarantined_orphan_transactions.csv`); imputed **20** missing `amount` values via grouped agent/type medians; flagged **53** Tukey IQR outliers (`is_iqr_outlier`) and **5** extreme `KES 250,000` transactions (`is_extreme_outlier`). | 

### Data Privacy & Governance

In compliance with the **Kenya Data Protection Act (2019)**, all agent and transaction records use pseudonymous surrogate identifiers (`agent_id` and `txn_id`) with personally identifiable information (PII) omitted and location granularity restricted to county level.