# ANALYSIS Project

Operational audits and performance studies for finance, sales, logistics, marketing, and warehouse delivery. Each folder is a self-contained engagement: source files, the scripts that clean and reconcile them, and the tables, charts, and reports already produced from those files.

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white">
  <img alt="pandas" src="https://img.shields.io/badge/pandas-Data_preparation-150458">
  <img alt="SQLite" src="https://img.shields.io/badge/SQLite-Audit_databases-003B57?logo=sqlite&logoColor=white">
  <img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white">
</p>

## Contents

- [What this repository contains](#what-this-repository-contains)
- [Findings at a glance](#findings-at-a-glance)
- [How each engagement is laid out](#how-each-engagement-is-laid-out)
- [Requirements](#requirements)
- [1. Finance Audit](#1-finance-audit)
- [2. Monthly Budget Analysis](#2-monthly-budget-analysis)
- [3. FX Sales Analysis](#3-fx-sales-analysis)
- [4. Harborline Logistics](#4-harborline-logistics)
- [5. Marketing Campaign Analysis](#5-marketing-campaign-analysis)
- [6. Sales Training Analysis](#6-sales-training-analysis)
- [7. Warehouse SLA Audit](#7-warehouse-sla-audit)
- [Re-running the work](#re-running-the-work)
- [Repository map](#repository-map)

## What this repository contains

Seven engagements share one working pattern. Raw extracts stay in a source folder. Python prepares rows (types, duplicates, joins, calculated fields). SQL checks those rows against budgets, caps, or service rules and writes the exceptions. Notebooks and HTML reports present the result with the charts embedded, so a report still renders after the folder is moved.

```mermaid
flowchart LR
    src["Source files<br/>CSV, Excel, SQLite"]
    prep["Python<br/>clean, join, calculate"]
    audit["SQL<br/>reconcile and flag"]
    pub["Published outputs<br/>CSV, HTML, charts, notebooks"]
    src --> prep --> audit --> pub
    prep --> pub
```

| Engagement | Question it answers | Period covered |
| --- | --- | --- |
| [Finance Audit](#1-finance-audit) | Which departments exceeded a monthly cap, and which large transactions sit inside an over-budget department? | March 2024 |
| [Monthly Budget Analysis](#2-monthly-budget-analysis) | Which March construction categories need written approval against the amounts agreed on 12 May 2026? | March cycle, reviewed June 2026 |
| [FX Sales Analysis](#3-fx-sales-analysis) | What did Q3 sales total in USD after joining published FX rates, and which deals had no rate? | Q3 2024 |
| [Harborline Logistics](#4-harborline-logistics) | Which regions beat target, and which orders above $5,000 were audited? | January 2023 onward, 120 orders |
| [Marketing Campaign Analysis](#5-marketing-campaign-analysis) | How did four campaigns spend, click, and convert across a full year, and again in the Q1 follow-up? | Full year 2023, plus Q1 2024 follow-up |
| [Sales Training Analysis](#6-sales-training-analysis) | Did average monthly sales rise after Advanced Sales Techniques training? | January–June 2023 |
| [Warehouse SLA Audit](#7-warehouse-sla-audit) | Which carriers delivered past the contracted hour cap, and what penalty applies? | Shipment log beginning July 2023 |

## Findings at a glance

| Engagement | Headline result |
| --- | --- |
| Finance Audit | Net spend **$67,270** across **35** transactions. **Marketing** is the only over-budget department (**$26,000** vs a **$25,000** cap, **104%**). **Legal** spent **$9,300** with no budget row. Four Marketing transactions above **$500** are logged. |
| Monthly Budget Analysis | Reviewed March total **$825,600**, against **$810,000** agreed on 12 May 2026. Approval is requested for **Site Preparation ($85,000)** and **Interior Finishing ($135,500)**. Electrical matches the agreed **$108,000**. |
| FX Sales Analysis | **47** of **50** deals converted to **$44,749.59**. Europe leads at **$27,963.13**. Three deals (NGN, ARS, and one USD row) have no published rate and are excluded from the regional totals. Five spot checks match the merged rate with a difference of **0**. |
| Harborline Logistics | **120** orders, **$340,625.19** revenue. South is the largest region at **$70,011.41**. **17** orders have no region code. **20** high-value orders (revenue above **$5,000** inside top regions) total **$128,541.31**. |
| Marketing Campaign Analysis | Full-year file: **5,388** rows, **$1,485,599.18** spend, **4.32%** CTR, **17.55%** conversion rate. All four campaigns trip the anomaly rule (spend above **$300,000** and conversions below **14,000**). Every channel also exceeds its annual cap. |
| Sales Training Analysis | All **15** matched representatives improved. Average change **+19.03%**, from **+16.13%** (Diana Prince) to **+21.90%** (Charlie Brown). |
| Warehouse SLA Audit | **120** shipments, net freight **$5,545**. **CarrierA** breached **19** times (**$190** penalty) and **CarrierC** breached **10** times (**$200**). **30** CarrierD shipments have no contract row. |

## How each engagement is laid out

Most projects use the same three roles:

| Folder | Role |
| --- | --- |
| `Source_Data`, `Datasets`, `Monthly_CSVs`, `Q1_Followup` | Inputs. Leave these unchanged when re-running a script. |
| `Scripts` | Python and SQL that produce the metrics, flags, charts, and HTML. |
| `Audit_Deliverables`, `Final_Deliverables`, `Deliverables`, `Reports` | Files intended to be read: summaries, exception lists, charts, notebooks, and HTML. |

SQLite files store the tables the audit already materialized. The `.sql` files keep the queries. A few of those queries `INSERT` or `UPDATE`. Re-running them against the saved database will add or change rows. Read the [re-run notes](#re-running-the-work) before doing that.

Jupyter checkpoint folders (`.ipynb_checkpoints`) are editor copies of notebooks and CSV exports. The files outside those folders are the copies to use.

## Requirements

Analyses run locally. No service account or network call is required.

| Tool | Used for |
| --- | --- |
| Python 3 | Cleaning, metrics, charts, HTML |
| `pandas` | Tabular work and Excel reads |
| `matplotlib` | Bar, line, pie, and scatter charts |
| `openpyxl` | `.xlsx` budgets and carrier caps |
| Jupyter | Narrative notebooks shipped with five of the projects |
| SQLite (`sqlite3` or any client) | Finance, Harborline, warehouse, and campaign audit databases |

```bash
pip install pandas matplotlib openpyxl
```

---

## 1. Finance Audit

**Folder:** [`Finance_Audit`](Finance_Audit)

Month-end check of March 2024 department expenses against the monthly limits workbook. The audit totals each department, separates refunds from gross spend, names departments over the cap, names spend with no cap, and logs individual Marketing transactions above $500.

### Inputs

| File | Contents |
| --- | --- |
| `Source_Data/department_expenses.csv` | 35 lines: `transaction_date`, `description`, `gross_amount`, `department`. Negative amounts are refunds. |
| `Source_Data/department_budgets.xlsx` | Monthly limit and budget owner for IT, Marketing, Sales, HR, Operations, and Facilities. |
| `Source_Data/month_end_audit.db` | Materialized audit tables listed below. |

Budget caps in the workbook:

| Department | Monthly limit | Owner |
| --- | ---: | --- |
| IT | 15,000 | Alice |
| Marketing | 25,000 | Bob |
| Sales | 12,000 | Charlie |
| HR | 8,000 | Diana |
| Operations | 20,000 | Eve |
| Facilities | 10,000 | Frank |

Legal appears in the expense file and has no row in the budget workbook.

### Scripts

Run the SQL in this order. The statements use the working name `transactions` for the expense table. In the saved database that table is `department_expenses`.

| Script | What it does |
| --- | --- |
| `Scripts/import_reconciliation.sql` | Counts rows and sums `gross_amount` as a control total before any flagging. |
| `Scripts/department_aggregation.sql` | Per department: transaction count, gross spend (positive amounts), refunds (negative amounts), and net spend. |
| `Scripts/budget_crosscheck.sql` | Keeps departments that appear in both the aggregation and the over-budget list. |
| `Scripts/budget_audit.sql` | Adds `flagged_as_overbudget`, sets it for departments on the over-budget list, and builds `audit_log` for flagged rows with `gross_amount > 500`. Reason text: `Exceeds 500 in overbudget department`. This script writes to the database. |
| `Scripts/audit_export.sql` | Joins flagged transactions to `audit_log` on date and department for the findings export. |

### Database tables

`Source_Data/month_end_audit.db`

| Table | Rows | Columns |
| --- | ---: | --- |
| `department_expenses` | 35 | date, description, gross amount, department, `flagged_as_overbudget` |
| `department_aggregation` | 7 | department, transaction count, gross spend, refunds, net spend |
| `overbudget_departments` | 1 | name, monthly limit, owner, net spend, variance, utilization, status |
| `audit_log` | 4 | date, department, amount, flagging reason |

### Published results

From `Audit_Deliverables/department_aggregation.csv`:

| Department | Transactions | Gross spend | Refunds | Net spend |
| --- | ---: | ---: | ---: | ---: |
| Facilities | 5 | 3,870 | 0 | 3,870 |
| HR | 5 | 4,900 | 0 | 4,900 |
| IT | 6 | 9,250 | −500 | 8,750 |
| Legal | 4 | 9,800 | −500 | 9,300 |
| Marketing | 5 | 28,000 | −2,000 | 26,000 |
| Operations | 6 | 10,900 | −400 | 10,500 |
| Sales | 4 | 3,950 | 0 | 3,950 |
| **Total** | **35** | | | **67,270** |

Exceptions:

- **Marketing** is `Over Budget`. Net **$26,000** against a **$25,000** limit. Variance **$1,000**. Utilization **104%**. Owner: Bob.
- **Legal** is `Unbudgeted`. Net **$9,300** (`unbudgeted_departments.csv`).
- Four Marketing postings are in `audit_findings_report.csv`, all with the reason `Exceeds 500 in overbudget department`:

| Date | Amount |
| --- | ---: |
| 2024-03-05 | 8,500 |
| 2024-03-10 | 9,500 |
| 2024-03-20 | 3,500 |
| 2024-03-25 | 6,500 |

### Outputs

| File | Role |
| --- | --- |
| `Audit_Deliverables/department_aggregation.csv` | Department totals |
| `Audit_Deliverables/overbudget_departments.csv` | Cap breach |
| `Audit_Deliverables/unbudgeted_departments.csv` | Spend with no cap |
| `Audit_Deliverables/audit_findings_report.csv` | Transaction-level flags |
| `Audit_Deliverables/department_budgets.xlsx` | Budget reference copied with the deliverables |

---

## 2. Monthly Budget Analysis

**Folder:** [`Monthly Budget Analysis`](Monthly%20Budget%20Analysis)

March category review for a construction client. The folder holds the archive draft, the client’s 12 May 2026 agreed amounts, the reviewed summary, the short approval note, and the March call notes from 3 June 2026.

The client asked for a short approval line with the exact amount, a clear explanation of any finishing-work increase, and no extra write-up. Structural and electrical progress were already accepted. Electrical was agreed at **$108,000** after the panel-upgrade discussion and does not need another approval. Any amount above the signed figures needs written approval. Interior Finishing was left open at the May meeting.

### Three baselines

| Category | Archive draft | Agreed 12 May 2026 | Reviewed file | Reviewed minus agreed |
| --- | ---: | ---: | ---: | ---: |
| Site Preparation | 80,000 | 82,000 | 85,000 | +3,000 |
| Structural Work | 250,000 | 262,000 | 262,000 | 0 |
| Electrical | 95,000 | 108,000 | 108,000 | 0 |
| Plumbing | 70,000 | 70,000 | 71,500 | +1,500 |
| Interior Finishing | 120,000 | 125,000 | 135,500 | +10,500 |
| Landscaping | 45,000 | 46,000 | 46,000 | 0 |
| Project Management | 60,000 | 62,000 | 62,000 | 0 |
| Design | 55,000 | 55,000 | 55,600 | +600 |
| **Total** | **775,000** | **810,000** | **825,600** | **+15,600** |

`Report Content.txt` is the client-facing note:

1. It describes Interior Finishing as the largest move off the **draft**: from **120,000** to **135,000** (**+15,500**, **12.92%**), and states that this is **10,500** above the agreed **125,000**.
2. The approval sentence asks for **Site Preparation at 85,000** (+3,000 over agreed) and **Interior Finishing at 135,500** (+10,500 over agreed), and states that **Electrical at 108,000** matches the agreed amount.

The reviewed CSV is the figure file. Its Interior Finishing amount is **135,500**, which matches the approval sentence. The commentary’s **135,000** is the round number used to describe the move off the 120,000 draft. Plumbing (**+1,500**) and Design (**+600**) are also above the May agreement in the reviewed file; the written approval request names Site Preparation and Interior Finishing.

### Files

| File | Role |
| --- | --- |
| `budget_summary_reviewed.csv` | Reviewed category amounts. Total **$825,600**. |
| `Archive/budget_summary_draft.csv` | Earlier draft. Total **$775,000**. |
| `Archive/meeting_notes_old.txt` | 12 May 2026 alignment. Source of the agreed amounts. |
| `client_feedback_march.txt` | 3 June 2026 call. Finishing cost is the client’s main concern. |
| `Report Content.txt` | Comment and approval recommendation. |
| `Reports/budget_review_march.pdf` | Review document |
| `Reports/budget_review_march.odt` | Same review in Writer format |
| `Reports/budget_analysis_march.ods` | Spreadsheet analysis |
| `archive_2026.7z` | Compressed archive of the cycle |

---

## 3. FX Sales Analysis

**Folder:** [`FXAnalysis`](FXAnalysis)

Converts Q3 2024 sales from local currency into USD, keeps deals that have no published rate, and reports regional totals only from rows that converted. A five-row spot check confirms the merged rate matches the reference rate.

### Inputs

| File | Contents |
| --- | --- |
| `Datasets/q3_sales_raw.csv` | 50 transactions: `transaction_id`, `date`, `region`, `product`, `currency`, `local_amount`. Regions: Africa, Europe, Asia, North America, South America. Products include Gadget X, Gadget Y, Widget A, Widget B, Service Pack, License Key, Component Z, and Hardware Unit. |
| `Datasets/fx_rates_reference.csv` | 57 published `date` + `currency` rates to USD. |
| `spot_checks.csv` | Five transactions, one per region, with `rate_to_usd`, `merged_rate`, and `difference`. |

Currencies in the sales file: KES, GBP, KRW, USD, COP, ARS, INR, CNY, CAD, EUR, CHF, EGP, BRL, JPY, MXN, ZAR, NGN.

### Pipeline

Scripts live in `Scripts/` and read or write paths relative to the **FXAnalysis** folder (the folder that contains `Datasets/`).

| Step | Script | Result |
| --- | --- | --- |
| 1 | `rate_merger.py` | Left-joins sales to rates on `date` and `currency`. Sets `rate_status` to `Published` or `Missing`. Writes `q3_sales_merged.csv`. Does not drop missing rates. |
| 2 | `currency_converter.py` | Prints how many missing rates each currency has. Sets `usd_amount = round(local_amount * rate_to_usd, 2)` when a rate exists, otherwise blank. Writes `q3_sales_enriched.csv`. |
| 3 | `regional_summary.py` | Drops rows with no `usd_amount`. Aggregates `total_usd_sales`, `transaction_count`, and `average_order_value` by region, rounded to two decimals, sorted by sales descending. Writes `regional_summary.csv` and an 800×600 bar chart, `region_sales_chart.png` (8×6 inches at 100 dpi). |
| 4 | `build_report.py` | Builds `q3_sales_summary.html` with the summary table, the chart embedded as base64, and the spot-check table. If `spot_checks.csv` is absent, the HTML says the Excel reconciliation still needs to be completed. |

`FX_Sales_Analysis.ipynb` is the notebook walkthrough of the same flow.

### Published results

`Datasets/q3_sales_enriched.csv` has all **50** transactions. **3** are `Missing` and are left out of the money totals:

| Transaction | Currency | Region | Local amount |
| --- | --- | --- | ---: |
| TXN-0039 | NGN | Africa | 125,000.00 |
| TXN-0044 | ARS | South America | 2,890.15 |
| TXN-0050 | USD | North America | 3,150.00 |

Regional totals in `Reports/regional_summary.csv` (47 converted transactions, **$44,749.59**):

| Region | Total USD | Transactions | Average order |
| --- | ---: | ---: | ---: |
| Europe | 27,963.13 | 10 | 2,796.31 |
| North America | 12,160.68 | 7 | 1,737.24 |
| Asia | 2,803.01 | 12 | 233.58 |
| South America | 1,570.01 | 10 | 157.00 |
| Africa | 252.76 | 8 | 31.60 |

The five spot checks (TXN-0001 through TXN-0005, covering Africa, Europe, Asia, North America, and South America) each show `difference = 0`.

### Outputs

| File | Role |
| --- | --- |
| `Datasets/q3_sales_merged.csv` | Sales with rate and `rate_status` |
| `Datasets/q3_sales_enriched.csv` | Adds `usd_amount` |
| `Reports/regional_summary.csv` | Region rollup |
| `Charts/region_sales_chart.png` | Regional bar chart |
| `Reports/q3_sales_summary.html` | Report with embedded chart and spot checks |
| `FX_Sales_Analysis.ipynb` | Notebook |

---

## 4. Harborline Logistics

**Folder:** [`Harborline_Logistics`](Harborline_Logistics)

Sales audit for Harborline: repair dates and region labels, fill gaps, price each order, attach territory codes, then separate high-performing regions and high-value orders.

### Inputs

| File | Contents |
| --- | --- |
| `Source_Data/sales_data.csv` | 120 orders: `order_id`, `order_date`, `region`, `product_category`, `units_sold`, `unit_price_usd`, `sales_rep`. Categories include Apparel, Electronics, Toys, and Home Goods. |
| `Source_Data/region_codes.csv` | North, South, East, West, and Central, each with a `region_code` (`REG-N` through `REG-C`) and a territory manager. |
| `Source_Data/harborline_sales.db` | Cleaned orders, high-performing regions, and the audit log. |

### Pipeline

Python scripts expect to be run with their relative paths resolving to `Source_Data/` and to the folder where `cleaned_sales.csv` is written. The copies published for reading are under `Audit_Deliverables/`.

| Step | Script | Rule |
| --- | --- | --- |
| 1 | `Scripts/clean_and_merge.py` | Parses `order_date` with mixed formats. Strips and capitalizes `region`. Fills missing `units_sold` and `unit_price_usd` with the column median. `order_revenue = round(units_sold * unit_price_usd, 2)`. Left-joins region codes. Unmatched code and manager become `Unknown Region` and `Unknown Manager`. `unmatched_region` is true when the code is `Unknown Region`. |
| 2 | `Scripts/build_charts.py` | Bar chart of revenue by region (`region_sales_plot.png`) and a monthly line (`monthly_trend_plot.png`). |
| 3 | `Scripts/regional_audit.sql` | Revenue and order count by region and code, plus rows whose `region_code` is null. |
| 4 | `Scripts/flag_high_value.sql` | Inserts into `audit_log` every order with `order_revenue > 5000` that sits in a top region. Status: `HIGH_VALUE_AUDITED`. This script writes to the database. |
| 5 | `Scripts/export_findings.sql` | Joins orders, top regions, and the audit log for the findings extract. |
| 6 | `Scripts/generate_report.py` | HTML report: total revenue, order count, high-value count, both charts embedded as base64, top 10 orders, and the audited high-value table. |

`Audit_Deliverables/Harborline_Sales_Analysis.ipynb` is the notebook.

SQL uses the working names `sales_orders` and `top_regions`. The saved database uses `cleaned_sales` and `high_performing_regions`.

### Database tables

| Table | Rows | Role |
| --- | ---: | --- |
| `cleaned_sales` | 120 | Orders after cleaning and the region join |
| `high_performing_regions` | 5 | Regions that beat target, plus the unknown-region bucket |
| `audit_log` | 20 | High-value audited orders |

### Published results

Cleaned file: **120** orders, revenue **$340,625.19**, of which **17** are unmatched to a region code.

`Audit_Deliverables/regional_summary.csv`:

| Region | Code | Revenue | Orders |
| --- | --- | ---: | ---: |
| South | REG-S | 70,011.41 | 22 |
| Central | REG-C | 66,279.40 | 18 |
| North | REG-N | 57,884.38 | 20 |
| West | REG-W | 52,376.31 | 27 |
| Unknown region | Unknown Region | 49,737.03 | 17 |
| East | REG-E | 44,336.66 | 16 |

High-performing regions (`high_performing_regions.csv`). East is the coded region absent from this list. Unknown-region revenue is reported and marked not eligible for commission.

| Region | Target | Variance | Commission |
| --- | ---: | ---: | --- |
| Central | 60,000 | +6,279.40 | Tier 1 — 10% |
| North | 55,000 | +2,884.38 | Tier 2 — 7% |
| South | 65,000 | +5,011.41 | Tier 1 — 10% |
| West | 50,000 | +2,376.31 | Tier 3 — 5% |
| Unknown region | 0 | +49,737.03 | Not eligible |

`audited_high_value_orders.csv`: **20** orders tagged `HIGH_VALUE_AUDITED`, combined revenue **$128,541.31**.

### Outputs

| File | Role |
| --- | --- |
| `Audit_Deliverables/cleaned_sales.csv` | Analysis-ready orders |
| `Audit_Deliverables/regional_summary.csv` | Region totals |
| `Audit_Deliverables/high_performing_regions.csv` | Target, variance, commission tier |
| `Audit_Deliverables/audited_high_value_orders.csv` | Orders above $5,000 in top regions |
| `Audit_Deliverables/regional_reconciliation.xlsx` | Reconciliation workbook |
| `Audit_Deliverables/region_sales_plot.png` | Revenue by region |
| `Audit_Deliverables/monthly_trend_plot.png` | Monthly revenue |
| `Audit_Deliverables/analysis_report.html` | Report with embedded charts |
| `Audit_Deliverables/Harborline_Sales_Analysis.ipynb` | Notebook |

---

## 5. Marketing Campaign Analysis

**Folder:** [`Marketing_Campaign_Analysis`](Marketing_Campaign_Analysis)

Two passes over the same shape of data.

1. **Full year.** Twelve monthly CSVs (January–December) are inspected, stacked, de-duplicated, typed, and filled. Metrics, six charts, an HTML report, and two SQL checks follow.
2. **Q1 follow-up.** `automation_script.py` repeats that path for `Jan2.csv`, `Feb2.csv`, and `Mar2.csv`, and writes a verification CSV plus a verification report.

Channels are Social, Search, Email, and Display. Campaigns are CampA, CampB, CampC, and CampD. Annual caps in `Reference_Data/channel_caps.csv`:

| Channel | Annual budget limit |
| --- | ---: |
| Social | 50,000 |
| Search | 60,000 |
| Email | 30,000 |
| Display | 40,000 |

The same defaults are hard-coded in `generate_visuals.py` and `automation_script.py`. The follow-up script uses `channel_caps.xlsx` when that workbook is on the search path, and otherwise these defaults.

### Inputs

| Path | Contents |
| --- | --- |
| `Monthly_CSVs/*.csv` | One file per month, columns `Date`, `Campaign`, `Channel`, `Impressions`, `Clicks`, `Spend`, `Conversions`. January alone is 450 rows and already contains blank impressions and conversions. |
| `Q1_Followup/Jan2.csv`, `Feb2.csv`, `Mar2.csv` | Follow-up extract covering 2024-01-01 through 2024-03-15. |
| `Reference_Data/channel_caps.csv` | Annual limits. |
| `Reference_Data/campaign_audit.db` | `channel_caps` (4 rows) and `combined_cleaned` (5,388 rows). |

### Full-year scripts

Run from the project folder so `Monthly_CSVs/` and the output filenames resolve.

| Script | What it does |
| --- | --- |
| `Scripts/inspect_monthly_csvs.py` | For each monthly file: shape, head, dtypes, duplicate count, and null counts. |
| `Scripts/combine_and_clean.py` | Concatenates every CSV in `Monthly_CSVs`, drops duplicate rows, parses `Date`, coerces the four numeric columns, and fills nulls with the column median. Writes `combined_cleaned.csv`. |
| `Scripts/campaign_metrics.py` | Spend by channel, row-level CTR (`Clicks / Impressions`), conversion rate by campaign (`Conversions / Clicks`), and monthly spend. Writes channel spend to `campaign_summary_metrics.csv`. |
| `Scripts/generate_visuals.py` | Six 300 dpi charts and `summary_report.html` with those charts embedded. Budget bars use the caps above. |
| `Scripts/channel_audit.sql` | Channels whose total spend exceeds `Annual_Budget_Limit`. |
| `Scripts/anomaly_check.sql` | Campaigns with `SUM(Spend) > 300000` and `SUM(Conversions) < 14000`. Conversion rate is `SUM(Conversions) * 100 / SUM(Clicks)`. |

Charts written by the full-year script:

| File | View |
| --- | --- |
| `Charts/channel_spend.png` | Total spend by channel |
| `Charts/campaign_conversion_rates.png` | Conversion rate by campaign |
| `Charts/monthly_spend_trends.png` | Spend by month |
| `Charts/channel_click_share.png` | Share of clicks |
| `Charts/impressions_vs_conversions.png` | Scatter, colour = spend |
| `Charts/budget_utilization.png` | Actual spend beside the annual cap, with a utilization label |

### Q1 follow-up script

`Scripts/automation_script.py` finds `Q1_Followup` whether the working directory is `Scripts`, the project folder, or the follow-up folder itself. It keeps January → February → March order, tags each row with `Source_File`, drops duplicates on the business columns, parses dates, fills numeric nulls with the median (or 0 if the median is undefined), sorts by date, and drops the helper column.

It then writes six Q1 charts into `Charts/` (`q1_channel_spend.png`, `q1_campaign_conversion_rates.png`, `q1_monthly_spend_trends.png`, `q1_channel_click_share.png`, `q1_impressions_vs_conversions.png`, `q1_budget_utilization.png`) and `verification_report.html` with the images embedded. The report’s executive tiles are record count, spend, clicks, conversions, click-through rate, and conversion rate, plus a channel table of Q1 spend, annual limit, and utilization.

From the project folder:

```bash
python Scripts/automation_script.py
```

### Published results

**Full year** (`Final_Deliverables/combined_cleaned.csv`): **5,388** rows from **2023-01-01** to **2023-12-28**.

| Measure | Value |
| --- | ---: |
| Spend | $1,485,599.18 |
| Impressions | 6,761,400 |
| Clicks | 292,165 |
| Conversions | 51,267 |
| Click-through rate | 4.32% |
| Conversion rate | 17.55% |

Spend by channel (`campaign_summary_metrics.csv`). Each channel is above its annual cap, which is what `channel_audit.sql` returns.

| Channel | Spend | Cap | Utilization |
| --- | ---: | ---: | ---: |
| Display | 378,611.35 | 40,000 | 946.5% |
| Email | 377,737.99 | 30,000 | 1,259.1% |
| Social | 366,680.02 | 50,000 | 733.4% |
| Search | 362,569.82 | 60,000 | 604.3% |

Campaigns returned by the anomaly rule (`flagged_campaigns.csv`):

| Campaign | Spend | Conversions | Conversion rate |
| --- | ---: | ---: | ---: |
| CampA | 373,781.49 | 12,569 | 17.04% |
| CampB | 375,063.37 | 12,663 | 17.42% |
| CampC | 365,291.37 | 13,256 | 18.15% |
| CampD | 371,462.95 | 12,779 | 17.58% |

**Q1 follow-up** (`verification_combined.csv`): **720** rows, **2024-01-01** to **2024-03-15**, spend **$193,638.74**, CTR **4.45%**, conversion rate **16.92%**.

| Channel | Q1 spend | Annual cap | Q1 utilization of the annual cap |
| --- | ---: | ---: | ---: |
| Social | 49,841.84 | 50,000 | 99.7% |
| Email | 49,535.88 | 30,000 | 165.1% |
| Display | 47,981.88 | 40,000 | 120.0% |
| Search | 46,279.14 | 60,000 | 77.1% |

Email and Display are already past the annual cap inside this Q1 extract. Social is within **$160** of its annual cap. Search remains inside the cap.

### Outputs

| File | Role |
| --- | --- |
| `Final_Deliverables/combined_cleaned.csv` | Full-year analysis file |
| `Final_Deliverables/campaign_summary_metrics.csv` | Spend by channel |
| `Final_Deliverables/flagged_campaigns.csv` | Anomaly-rule campaigns |
| `Final_Deliverables/summary_report.html` | Full-year visual report |
| `Final_Deliverables/verification_combined.csv` | Cleaned Q1 follow-up extract |
| `Final_Deliverables/verification_report.html` | Q1 visual report |
| `Final_Deliverables/Marketing_Campaign_Report.xlsx` | Workbook export |
| `Final_Deliverables/Campaign_Analysis.ipynb` | Notebook |
| `Charts/` | Full-year and `q1_*` chart PNGs |

---

## 6. Sales Training Analysis

**Folder:** [`SalesTrainingAnalysis`](SalesTrainingAnalysis)

Measures the change in average monthly sales for representatives who completed **Advanced Sales Techniques**. The comparison is each person’s average in months before the completion date against the average in the completion month and after.

### Inputs

| File | Contents |
| --- | --- |
| `Source_Data/sales_performance.csv` | 90 rows. `employee_id`, `name`, `month`, `sales_amount`. January 2023 through June 2023, 15 employees. |
| `Source_Data/training_completions.csv` | The same 15 employees with `training_completion_date` from 5 March 2023 through 25 April 2023. |

### Pipeline

Scripts read and write relative to the project folder (`Source_Data/` for inputs; CSV, PNG, and HTML land in the working directory). Published copies are in `Deliverables/`.

| Step | Script | Rule |
| --- | --- | --- |
| 1 | `Scripts/merge_training_data.py` | Outer join on `employee_id`. `match_status` is `Matched` when the id is in both files, otherwise `Missing in one or both datasets`. Writes `merged_sales_training.csv`. |
| 2 | `Scripts/calculate_sales_impact.py` | Keeps `Matched` rows. For each employee, average sales where `month < training_completion_date`, and where `month >= training_completion_date`. `pct_change = round((after − before) / before × 100, 2)` when the before-average is above zero; otherwise 0. Writes `sales_training_impact_report.csv`. |
| 3 | `Scripts/build_impact_report.py` | Bar chart coloured green for a positive change and red for a negative one (`sales_impact_chart.png`). HTML report with headcount, average percent change, count of positive results, the embedded chart, and a row per representative. |

`Deliverables/Sales_Training_Analysis.ipynb` is the notebook.

### Published results

All **15** matched representatives show a positive change. Average **+19.03%**. Lowest **+16.13%**, highest **+21.90%**.

| Representative | Completion | Avg before | Avg after | Change |
| --- | --- | ---: | ---: | ---: |
| Charlie Brown | 2023-04-01 | 5,250.00 | 6,400.00 | +21.90% |
| Bob Jones | 2023-03-20 | 4,850.00 | 5,900.00 | +21.65% |
| George Martin | 2023-03-25 | 5,350.00 | 6,500.00 | +21.50% |
| Alice Smith | 2023-03-15 | 5,050.00 | 6,100.00 | +20.79% |
| Julia Roberts | 2023-03-05 | 5,050.00 | 6,100.00 | +20.79% |
| Oscar Martinez | 2023-03-22 | 5,150.00 | 6,200.00 | +20.39% |
| Fiona Gallagher | 2023-03-10 | 5,150.00 | 6,200.00 | +20.39% |
| Laura Croft | 2023-03-30 | 5,650.00 | 6,800.00 | +20.35% |
| Kevin Hart | 2023-04-25 | 4,887.50 | 5,750.00 | +17.65% |
| Hannah Abbott | 2023-04-05 | 4,987.50 | 5,850.00 | +17.29% |
| Mike Ross | 2023-04-12 | 5,512.50 | 6,450.00 | +17.01% |
| Nancy Wheeler | 2023-04-18 | 5,187.50 | 6,050.00 | +16.63% |
| Evan Wright | 2023-04-15 | 5,187.50 | 6,050.00 | +16.63% |
| Ian Malcolm | 2023-04-20 | 5,712.50 | 6,650.00 | +16.41% |
| Diana Prince | 2023-04-10 | 5,812.50 | 6,750.00 | +16.13% |

### Outputs

| File | Role |
| --- | --- |
| `Deliverables/merged_sales_training.csv` | Outer join plus `match_status` |
| `Deliverables/sales_training_impact_report.csv` | Before, after, and percent change |
| `Deliverables/sales_impact_chart.png` | Percent change by representative |
| `Deliverables/training_impact_summary.html` | Report with embedded chart |
| `Deliverables/sales_training_reconciliation.xlsx` | Reconciliation workbook |
| `Deliverables/Sales_Training_Analysis.ipynb` | Notebook |

---

## 7. Warehouse SLA Audit

**Folder:** [`Warehouse_SLA_Audit`](Warehouse_SLA_Audit)

Compares shipment delivery hours with each carrier’s contracted maximum, prices the breach, and separates carriers that have no contract row. Negative `base_cost` values are already the damaged-return offsets, so net cost is the base cost as recorded.

### Inputs

| File | Contents |
| --- | --- |
| `Source_Data/shipment_logs.csv` | 120 shipments: `shipment_id`, `dispatch_date`, `zone`, `carrier`, `weight_kg`, `base_cost`, `delivery_hours`. Dispatch dates start 2023-07-01. Zones include North, South, East, and West. |
| `Source_Data/carrier_sla_caps.xlsx` | Contract terms below. |
| `Source_Data/warehouse_audit.db` | `shipment_logs` (120) and `breaching_carriers` (2). |

Contract caps:

| Carrier | Max hours | Rate per kg | Penalty per breach |
| --- | ---: | ---: | ---: |
| CarrierA | 48 | 5 | 10 |
| CarrierB | 90 | 5 | 15 |
| CarrierC | 48 | 5 | 20 |

CarrierD appears in the shipment log and is not on this sheet.

### Pipeline

| Step | Script | Rule |
| --- | --- | --- |
| 1 | `Scripts/clean_shipments.py` | Strips and lowercases carrier names on both the log and the cap sheet. Sets `net_cost = base_cost`. Sets `is_uncontracted` when the carrier is absent from the cap sheet. Writes `cleaned_shipments.csv` and prints shipment count, uncontracted count, and total net cost. |
| 2 | `Scripts/sla_reconciliation.sql` | Control total: shipment count and sum of `base_cost`. The query’s working table name is `shipments`; the database table is `shipment_logs`. |
| 3 | `Scripts/breach_crosscheck.sql` | Counts shipments whose `delivery_hours` exceed that carrier’s `Max_Hours`, by carrier. |
| 4 | `Scripts/penalty_export.sql` | One row per breaching shipment: id, carrier, hours, max hours, unit penalty, and the carrier’s total penalty. |
| 5 | `Scripts/build_sla_charts.py` | Joins cleaned shipments to the cap workbook, flags `delivery_hours > Max_Hours`, and draws an 800×600 grouped bar of net freight and total penalty by carrier (`carrier_sla_chart.png`, 100 dpi). |

`Audit_Deliverables/Warehouse_SLA_Audit.ipynb` is the notebook.

`clean_shipments.py` lowercases carrier names. The cap workbook and `breaching_carriers.csv` keep the original `CarrierA` style. Join keys need the same casing when those files are combined again.

### Published results

Cleaned log: **120** shipments, net freight **$5,545**, **30** uncontracted (CarrierD, 30 of 120). CarrierA, CarrierB, and CarrierC each have 30 shipments.

Carriers in `breaching_carriers.csv`:

| Carrier | Max hours | Shipments | Net freight | Avg hours | Breaches | Penalty each | Total penalty | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| CarrierA | 48 | 30 | 1,637.50 | 54.53 | 19 | 10 | 190 | SLA Breached |
| CarrierC | 48 | 30 | 1,357.50 | 41.33 | 10 | 20 | 200 | SLA Breached |

CarrierB’s cap is 90 hours, and CarrierB is not on the breach list. `sla_penalty_report.csv` lists the **29** breaching shipments (19 + 10) with hours, the 48-hour cap, and the penalty amounts above. Example hours on CarrierA include 72, 50, 65, and 55.

### Outputs

| File | Role |
| --- | --- |
| `Audit_Deliverables/cleaned_shipments.csv` | Normalized carriers, net cost, uncontracted flag |
| `Audit_Deliverables/breaching_carriers.csv` | Carrier-level breach and penalty summary |
| `Audit_Deliverables/sla_penalty_report.csv` | Shipment-level penalty rows |
| `Audit_Deliverables/carrier_sla_caps.xlsx` | Cap sheet copied with the deliverables |
| `Audit_Deliverables/carrier_sla_chart.png` | Net freight and penalty by carrier |
| `Audit_Deliverables/Warehouse_SLA_Audit.ipynb` | Notebook |

---

## Re-running the work

Published CSV, HTML, and PNG files in the deliverable folders are the reviewed results. Regenerating them is optional and depends on the working directory, because the scripts use relative paths.

| Project | Start here | Notes |
| --- | --- | --- |
| Finance Audit | `Finance_Audit` | SQL only. Point `transactions` at `department_expenses` before executing. `budget_audit.sql` alters the table and rebuilds `audit_log`. |
| Monthly Budget Analysis | The folder itself | No generator script. The reviewed CSV, the May notes, and `Report Content.txt` are the record. |
| FX Sales Analysis | `FXAnalysis` | `python Scripts/rate_merger.py`, then the converter, the regional summary, then `build_report.py`. Steps 2–4 read the previous step’s CSV from the current directory; move or copy `q3_sales_merged.csv` and `q3_sales_enriched.csv` to that directory if they are still only under `Datasets/`. |
| Harborline Logistics | `Harborline_Logistics` | `clean_and_merge.py` reads `Source_Data/` and writes `cleaned_sales.csv` in the current directory. Later scripts read that file from the current directory. `flag_high_value.sql` inserts into `audit_log`. |
| Marketing, full year | `Marketing_Campaign_Analysis` | `inspect_monthly_csvs.py`, then `combine_and_clean.py`, then `campaign_metrics.py` and `generate_visuals.py`. The last two expect `combined_cleaned.csv` in the current directory. |
| Marketing, Q1 | `Marketing_Campaign_Analysis` | `python Scripts/automation_script.py`. Path discovery is built in. |
| Sales Training | `SalesTrainingAnalysis` | `merge_training_data.py`, then `calculate_sales_impact.py`, then `build_impact_report.py`. |
| Warehouse SLA | `Warehouse_SLA_Audit` | `clean_shipments.py` reads `Source_Data/`. The chart script reads `cleaned_shipments.csv` from the current directory and the cap workbook from `Source_Data/`. Match carrier casing before joining the lowercase cleaned file to the workbook. |

Open the `.ipynb` files in Jupyter from the folder that already contains the cleaned CSV the notebook expects. Notebooks shipped here:

- `FXAnalysis/FX_Sales_Analysis.ipynb`
- `Harborline_Logistics/Audit_Deliverables/Harborline_Sales_Analysis.ipynb`
- `Marketing_Campaign_Analysis/Final_Deliverables/Campaign_Analysis.ipynb`
- `SalesTrainingAnalysis/Deliverables/Sales_Training_Analysis.ipynb`
- `Warehouse_SLA_Audit/Audit_Deliverables/Warehouse_SLA_Audit.ipynb`

HTML reports embed chart images as base64, so they open in a browser without a separate image path. Charts are also saved as PNG files beside the reports.

## Repository map

```text
ANALYSIS_Project
├── Finance_Audit
│   ├── Source_Data            expenses CSV, budget workbook, month_end_audit.db
│   ├── Scripts                five SQL audit steps
│   └── Audit_Deliverables     aggregation, exceptions, findings
├── Monthly Budget Analysis
│   ├── Archive                draft CSV and 12 May meeting notes
│   ├── Reports                PDF, ODT, ODS
│   ├── budget_summary_reviewed.csv
│   ├── client_feedback_march.txt
│   └── Report Content.txt
├── FXAnalysis
│   ├── Datasets               raw sales, FX rates, merged and enriched files
│   ├── Scripts                merge, convert, summarize, HTML
│   ├── Charts                 regional bar chart
│   ├── Reports                regional summary and HTML
│   └── FX_Sales_Analysis.ipynb
├── Harborline_Logistics
│   ├── Source_Data            orders, region codes, harborline_sales.db
│   ├── Scripts                clean, chart, SQL audit, HTML
│   └── Audit_Deliverables     cleaned orders, regions, high-value list, report
├── Marketing_Campaign_Analysis
│   ├── Monthly_CSVs           Jan–Dec campaign extracts
│   ├── Q1_Followup            Jan2, Feb2, Mar2
│   ├── Reference_Data         channel caps and campaign_audit.db
│   ├── Scripts                inspect, clean, metrics, visuals, Q1 automation, SQL
│   ├── Charts                 full-year and q1_* PNGs
│   └── Final_Deliverables     cleaned files, flags, HTML, notebook, workbook
├── SalesTrainingAnalysis
│   ├── Source_Data            monthly sales and completion dates
│   ├── Scripts                merge, impact, HTML
│   └── Deliverables           impact table, chart, HTML, notebook
└── Warehouse_SLA_Audit
    ├── Source_Data            shipment log, cap workbook, warehouse_audit.db
    ├── Scripts                clean, SQL reconciliation, penalty export, chart
    └── Audit_Deliverables     cleaned log, breaches, penalties, chart, notebook
```
