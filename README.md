# Utah Mortgage Lending Trends & Rate Dynamics Analysis

![Project Banner](screenshots/banner.webp)

![Project Type](https://img.shields.io/badge/Project_Type-Code--Based_Analytics-blue)
![Primary Language](https://img.shields.io/badge/Primary_Language-Python-blue)
![Analytics Tools](https://img.shields.io/badge/Analytics_Tools-SciPy_%7C_FastAPI-orange)
![Data Processing](https://img.shields.io/badge/Data_Processing-Pandas_%7C_NumPy_%7C_PyArrow-informational)
![Visualization Tools](https://img.shields.io/badge/Visualization_Tools-Recharts_%7C_Tailwind_CSS-purple)
![Dashboard Platform](https://img.shields.io/badge/Dashboard_Platform-Next.js_Web_Dashboard-red)
![Dataset Format](https://img.shields.io/badge/Dataset_Format-CSV_%2F_Parquet-green)
![Project Status](https://img.shields.io/badge/Project_Status-Completed-success)
![Project Year](https://img.shields.io/badge/Project_Year-2026-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

This project analyzes five years of Home Mortgage Disclosure Act (HMDA) Loan/Application Register (LAR) records for the State of Utah (`2018–2022`), encompassing 1,549,537 raw records across 99 attributes and 29 counties. It delivers an end-to-end Python data profiling, cleaning, transformation, and non-parametric statistical pipeline paired with a live-filtered FastAPI and Next.js analytical dashboard and a 15-slide executive presentation. By separating funded originations (`933,105` loans totaling `\$274.77B`) from secondary-market loan purchases (`165,278` loans), the analysis isolates how Utah's mortgage market transitioned from the pandemic refinancing boom into the 2022 monetary tightening shock.

## Business Understanding

Between 2018 and 2022, Utah's residential and multifamily mortgage market experienced an unprecedented rate cycle: pre-pandemic stability (`2018–2019`), historic ultra-low interest rates driving a massive refinancing surge (`2020–2021`), and aggressive monetary tightening in `2022` that triggered a sharp market contraction. Without isolating real credit originations from secondary-market purchases and decomposing borrower cost pressures across counties and underwriting segments, lenders and housing analysts cannot pinpoint where volume contraction, closing-cost inflation, and denial risk are most concentrated.

- **Q1 — Credit Volume Trajectory:** How did application volume, funded originations, and total dollar credit volume evolve in Utah from `2018` to `2022`?
- **Q2 — Loan Purpose & Product Mix Shift:** How did the composition of Home Purchase, Refinancing, Cash-Out Refinancing, Home Improvement, and Non-Conforming (Jumbo) loans shift between the low-rate boom (`2020–2021`) and rate tightening (`2022`)?
- **Q3 — Interest Rate & Closing-Cost Dynamics:** To what extent did contractual interest rates, rate spreads over APOR, total loan costs, and discount points usage shift across the 5-year rate cycle?
- **Q4 — Underwriting Risk & Lender Consolidation:** Which borrower and product risk segments (loan type, conforming status, DTI bucket, LTV, and denial reasons) exhibit the strongest disparities in pricing and denial rates, and how did lender concentration change?
- **Q5 — Regional Dynamics Across 29 Counties:** How are mortgage activity, loan sizes, property values, and 2018–2022 growth distributed across Utah's Wasatch Front Core, High-Growth & Metro Ring, and Rural & Non-Metro counties?

## Dataset & Data Sources

The primary data originates from five annual Utah HMDA Loan/Application Register CSV extracts (`utah_hmda_data_2018.csv` through `utah_hmda_data_2022.csv`), totaling `1,549,537` raw rows and `570.39 MB`. All five files share an identical 99-column schema covering loan product characteristics, underwriting actions, pricing and closing costs, borrower financial profiles, institutional Legal Entity Identifiers (`1,067` unique LEIs), and census tract indicators. Following deduplication and range validation, the unified dataset is persisted in Apache Parquet format (`88.48 MB`, `1,547,659` rows × `83` columns) alongside deterministic JSON summaries.

| Dataset | Source | Period | Rows | Columns | Format |
| --- | --- | --- | ---: | ---: | --- |
| `utah_hmda_data_2018.csv` | FFIEC / CFPB HMDA LAR (`UT`) | 2018 | 217,389 | 99 | CSV (80.03 MB) |
| `utah_hmda_data_2019.csv` | FFIEC / CFPB HMDA LAR (`UT`) | 2019 | 281,587 | 99 | CSV (104.04 MB) |
| `utah_hmda_data_2020.csv` | FFIEC / CFPB HMDA LAR (`UT`) | 2020 | 431,410 | 99 | CSV (160.17 MB) |
| `utah_hmda_data_2021.csv` | FFIEC / CFPB HMDA LAR (`UT`) | 2021 | 392,361 | 99 | CSV (145.22 MB) |
| `utah_hmda_data_2022.csv` | FFIEC / CFPB HMDA LAR (`UT`) | 2022 | 226,790 | 99 | CSV (80.93 MB) |
| `utah_hmda_cleaned_transformed_2018_2022.parquet` | Processed Pipeline Output | 2018–2022 | 1,547,659 | 83 | Parquet (88.48 MB) |
| `profiling_summary.json` | Stage 02–03 Profiling Output | 2018–2022 | — | — | JSON |
| `cleaning_transformation_summary.json` | Stage 04–05 Pipeline Summary | 2018–2022 | — | — | JSON |
| `eda_and_analysis_results.json` | Stage 06–07 Analytical Summary | 2018–2022 | — | — | JSON |

> Note: Raw CSVs and the 88.48 MB Parquet file are listed in `.gitignore` to comply with GitHub file size limits and can be regenerated locally from source extracts using the Python scripts in `scripts/`.

## Tech Stack

| Category | Technology | Purpose |
| --- | --- | --- |
| Programming Language | Python | Core data profiling, cleaning, transformation, statistical testing, and backend API |
| Data Engineering | Pandas, NumPy, PyArrow | Multi-year CSV ingestion, exact deduplication, feature engineering, and Parquet serialization |
| Statistical Analysis | SciPy | Kruskal-Wallis H, Mann-Whitney U, Chi-Square independence, and Spearman rank tests |
| Backend API | FastAPI, Uvicorn | High-speed REST service serving dynamically filtered aggregations from Parquet |
| Frontend Dashboard | Next.js, React, TypeScript | Interactive single-page dark-mode analytical web application |
| UI & Visualization | Tailwind CSS, Recharts, Lucide React | Responsive layout, multi-series charts, conditional bar charts, and executive KPI cards |
| Presentation & Design | Canva | Executive 15-slide presentation authoring and `.pptx` / `.pdf` export |

## Analytical Workflow

The project follows the standardized 10-stage Data Analytics lifecycle, with each stage documented in detail inside `reports/`.

| No. | Workflow | Status | Documentation |
| ---: | --- | --- | --- |
| 1 | Business Understanding | Mandatory (Completed) | [01. Business Understanding.md](reports/01.%20Business%20Understanding.md) |
| 2 | Data Understanding & Inspection | Mandatory (Completed) | [02. Data Understanding.md](reports/02.%20Data%20Understanding.md) |
| 3 | Data Profiling & Quality Assessment | Mandatory (Completed) | [03. Data Profiling & Quality Assessment.md](reports/03.%20Data%20Profiling%20%26%20Quality%20Assessment.md) |
| 4 | Data Cleaning | Conditional (Completed) | [04. Data Cleaning.md](reports/04.%20Data%20Cleaning.md) |
| 5 | Data Transformation & Preparation | Conditional (Completed) | [05. Data Transformation.md](reports/05.%20Data%20Transformation.md) |
| 6 | Exploratory Data Analysis (EDA) | Mandatory (Completed) | [06. Exploratory Data Analysis.md](reports/06.%20Exploratory%20Data%20Analysis.md) |
| 7 | Statistical Analysis | Conditional (Completed) | [07. Data Analysis.md](reports/07.%20Data%20Analysis.md) |
| 8 | Data Visualization | Mandatory (Completed) | [08. Data Visualization.md](reports/08.%20Data%20Visualization.md) |
| 9 | Insight Generation & Interpretation | Mandatory (Completed) | [09. Business Insights & Recommendations.md](reports/09.%20Business%20Insights%20%26%20Recommendations.md) |
| 10 | Reporting & Business Recommendation | Mandatory (Completed) | [10. Data Analysis Presentation.md](reports/10.%20Data%20Analysis%20Presentation.md) |

## Data Cleaning

Systematic data profiling in [01_profile_hmda.py](scripts/01_profile_hmda.py) revealed that while core categorical fields were 100% populated, numerical pricing and ratio columns contained `"NA"`/`"Exempt"` strings and severe decimal-entry outliers (`interest_rate` up to `20,625.0%`, `loan_to_value_ratio` up to `39,000,000%`, and a `\$23.80B` single-family loan typo). Conservative range gating in [02_clean_and_transform.py](scripts/02_clean_and_transform.py) sanitized distorted values to `NaN` while retaining valid transaction rows for volume and underwriting denominator integrity.

| Variable | Issue / Cleaning Rule | Records Affected | Action Taken | Before Mean → After Mean |
| --- | --- | ---: | --- | --- |
| Full 99-column rows | Exact duplicate rows across all columns | 1,878 | Dropped (`keep="first"`) | 1,549,537 → 1,547,659 rows |
| `county_code` | Missing (`NULL`) or non-Utah FIPS (`!= 49xxx`) | 10,339 + 29 | Flagged `is_valid_utah_county=False` | Preserved state totals; isolated 29 counties |
| `interest_rate` | `<= 0%` or `> 25%` (e.g., `375.0`, `20625.0`) | 343 | Nullified in `interest_rate_clean` | `3.9667%` → `3.8683%` (Median `3.50%`) |
| `loan_to_value_ratio` | `<= 0%` or `> 200%` (up to `39,000,000%`) | 255 | Nullified in `ltv_clean` | `110.3865%` → `72.8109%` (Median `76.07%`) |
| `loan_amount` | `> \$500M` or Single Family `> \$20M` | 23 | Flagged `is_extreme_loan_outlier=True` | `\$309,429.85` → `\$291,673.37` (Multifamily kept) |
| `income` | `<= 0` (`13,677`) or `> \$50M/yr` (`967`) | 14,644 | Nullified in `income_clean_k` & `income_usd` | `\$199.28K` → `\$123.39K` (Median `\$87.0K`) |
| `rate_spread` / `loan_term` | Spread `< -10` or `> 25 pp`; term `<= 0` or `> 600` mo | 26 + 72 | Nullified in clean columns | Eliminated `350.0 pp` & `999 mo` artifacts |

1. Load all five annual CSV files strictly as `dtype=str` to preserve leading-zero 5-digit county FIPS and 11-digit census tract codes.
2. Remove `1,878` exact 99-column duplicates using `drop_duplicates(keep="first")`, yielding `1,547,659` unique records.
3. Coerce `"NA"` and `"Exempt"` strings to `NaN` on continuous pricing and cost columns while mapping sentinel age codes (`8888` → `"Not Applicable"`, `9999` → `"Unknown"`).
4. Validate Utah county FIPS codes (`49001`–`49057`) and separate `29` out-of-state 2018–2019 FIPS entries from county rankings.
5. Apply non-destructive range gating to extreme numeric typos while retaining valid large-scale multifamily loans (`\$50M–\$140.88M`).

## Data Transformation & Preparation

To ensure metric consistency across five reporting years, [02_clean_and_transform.py](scripts/02_clean_and_transform.py) vertically integrates all five annual tables, scales income from thousands of USD to full USD (`income_usd = income_clean_k * 1000`), decodes HMDA regulatory codes into human-readable labels, and engineers underwriting pool flags and affordability ratios.

| Feature / Transformation | Formula / Business Logic | Output Type | Analytical Purpose |
| --- | --- | --- | --- |
| Underwriting Pool Flags | `is_originated` (`action_taken == "1"`), `is_purchased` (`"6"`), `is_decision_pool` (`{"1","2","3"}`), `is_application_pool` (`{"1".."5"}`) | Boolean | Prevents secondary-market purchases (`165,278`) from distorting originations (`933,105`) and denial rates (`13.94%`) |
| Regional Classification | Maps 29 Utah counties into `Wasatch Front Core` (4), `High-Growth & Metro Ring` (7), and `Rural & Non-Metro` (18) | String | Enables structural comparison between core metro markets and high-growth corridors |
| DTI Standardization | Parses mixed text/numeric DTI into `dti_midpoint` (`15.0`–`65.0`) and 6 ordered `dti_bucket` tiers + `"Missing / Exempt"` | Float / Category | Enables threshold risk analysis across `<20%` through `>=50%` |
| `loan_to_income_ratio` | `loan_amount_usd / income_usd` (where `income_usd > 0`) | Float Ratio | Quantifies borrower leverage relative to gross annual income |
| `total_cost_pct_of_loan` & `origination_cost_bps` | `(total_loan_costs_usd / loan_amount_usd) * 100`; `(origination_charges_usd / loan_amount_usd) * 10000` | % / Basis Points | Normalizes closing costs and origination charges relative to loan size |

1. Concatenate the 5 identical 99-column annual tables vertically along `activity_year` and retain `45` core raw columns alongside `38` engineered columns (`83` total).
2. Decode `action_taken`, `loan_purpose`, `loan_type`, `lien_status`, `occupancy_type`, `conforming_loan_limit`, and `denial_reason-1` into standardized business labels.
3. Map `county_code` into `county_name` and `utah_region` across all 29 official Utah counties.
4. Construct boolean pool masks (`is_originated`, `is_decision_pool`, `is_application_pool`, `is_purchased`, `is_high_dti`, `is_high_ltv`, `is_affordable_tract`).
5. Serialize the clean, typed dataset to compressed Apache Parquet (`utah_hmda_cleaned_transformed_2018_2022.parquet`, `88.48 MB`) for sub-second analytical queries.

## Statistical Analysis

Because monetary and interest rate distributions exhibit pronounced skewness (`loan_amount_usd` skewness `72.47`; `property_value_usd` skewness `113.29`) and multi-modal shifts across rate regimes, [03_eda_and_analysis.py](scripts/03_eda_and_analysis.py) applies robust central tendency (`median`, `IQR`) alongside four formal non-parametric and categorical statistical tests in SciPy.

| Statistical Test | Hypothesis Evaluated | Test Statistic | p-value | Analytical Conclusion |
| --- | --- | --- | ---: | --- |
| **Kruskal-Wallis H** | `interest_rate_clean` distribution parity across `2018–2022` | `H = 422,949.91` | `< 0.0001` | Interest rate distributions differ significantly across the 5-year rate cycle |
| **Mann-Whitney U** | `interest_rate_clean` shift between `2021` (med `2.990%`) and `2022` (med `4.625%`) | `U = 4,784,955,741.5` | `< 0.0001` | Confirmed `+163.5 bps` (`+1.635 pp`) jump during 2022 monetary tightening |
| **Mann-Whitney U** | `2022` `interest_rate_clean` gap: Home Purchase (`4.990%`) vs. Refinancing (`4.060%`) | `U = 675,048,549.0` | `< 0.0001` | 2022 homebuyers faced a `+93 bps` higher median rate than refinancing borrowers |
| **Chi-Square Independence** | Association between `dti_bucket` and `is_denied` across `decision_pool` | `χ² = 168,758.18` (`dof=5`) | `< 0.0001` | Denial outcomes strongly depend on DTI tier, spiking to `54.41%` at `>=50%` |
| **Spearman Rank Corr.** | `discount_points_usd` vs. `interest_rate_clean` (`2022` Conv. 1st-Lien Purchase, `n=19,763`) | `ρ = +0.0913` | `7.06e-38` | Weak positive annual correlation reflects intra-year rate escalation forcing points purchases |

```python
# Verified statistical hypothesis tests from scripts/03_eda_and_analysis.py
yr_rate_groups = [
    orig.loc[(orig["activity_year"] == yr) & orig["interest_rate_clean"].notna(), "interest_rate_clean"].values
    for yr in range(2018, 2023)
]
kw_stat, kw_p = stats.kruskal(*yr_rate_groups)

r21 = orig.loc[(orig["activity_year"] == 2021) & orig["interest_rate_clean"].notna(), "interest_rate_clean"].values
r22 = orig.loc[(orig["activity_year"] == 2022) & orig["interest_rate_clean"].notna(), "interest_rate_clean"].values
mw_21_22_u, mw_21_22_p = stats.mannwhitneyu(r21, r22, alternative="two-sided")

ct_dti = pd.crosstab(
    dec.loc[dec["dti_bucket"] != "Missing / Exempt", "dti_bucket"],
    dec.loc[dec["dti_bucket"] != "Missing / Exempt", "is_denied"],
)
chi2_dti, chi2_p, chi2_dof, _ = stats.chi2_contingency(ct_dti)
```

## Data Dictionary

Key standardized and engineered analytical fields stored in `utah_hmda_cleaned_transformed_2018_2022.parquet` (`83` columns total):

| Field | Data Type | Description |
| --- | --- | --- |
| `activity_year` | `int32` | HMDA reporting calendar year (`2018`–`2022`) |
| `lei` | `string` | Anonymized 20-character Legal Entity Identifier of reporting institution |
| `county_name` / `utah_region` | `string` | Official Utah county name (`29` counties) and regional tier (`Wasatch Front Core`, `High-Growth & Metro Ring`, `Rural & Non-Metro`) |
| `loan_purpose_label` / `loan_purpose_group` | `string` | Decoded loan purpose (`Home Purchase`, `Refinancing`, `Cash-Out Refinancing`, `Home Improvement`, `Other`) |
| `loan_type_label` / `conforming_label` | `string` | Program (`Conventional`, `FHA`, `VA`, `FSA/RHS`) and FHFA limit status (`Conforming`, `Non-Conforming (Jumbo)`) |
| `is_originated` / `is_decision_pool` | `bool` | Pool flags isolating funded loans (`action_taken = 1`) and underwriting decisions (`1, 2, 3`) |
| `loan_amount_usd` / `property_value_usd` | `float64` | Range-validated loan principal and property valuation in full USD |
| `income_usd` | `float64` | Gross annual borrower income converted from thousands to full USD (`<= 0` and `> \$50M` nullified) |
| `interest_rate_clean` / `rate_spread_clean` | `float64` | Contractual interest rate (`%`, `(0, 25]`) and spread over APOR (`pp`, `[-10, 25]`) |
| `ltv_clean` / `dti_bucket` | `float64` / `string` | Cleaned loan-to-value ratio (`%`, `(0, 200]`) and ordered debt-to-income tier (`<20%` to `>=50%`) |
| `total_loan_costs_usd` / `discount_points_usd` | `float64` | Total closing costs and borrower-paid discount points in USD |
| `denial_reason_1_label` | `string` | Primary regulatory reason code for denied mortgage applications (`action_taken = 3`) |

## Data Pipeline & ETL

The analytical architecture separates batch preprocessing (`scripts/`) from interactive aggregation (`dashboard/python/backend/main.py`) and browser rendering (`dashboard/python/frontend/`). Raw annual CSVs remain immutable while intermediate outputs flow deterministically into Parquet and JSON artifacts consumed by both the executive dashboard and presentation deliverables.

```mermaid
flowchart LR
    A["5 Raw Utah HMDA CSVs (2018-2022, 1.55M rows)"] --> B["01_profile_hmda.py (Schema & Missingness Audit)"]
    B --> C["profiling_summary.json"]
    A --> D["02_clean_and_transform.py (Dedupe, Gating, Feature Eng.)"]
    D --> E["utah_hmda_cleaned_transformed_2018_2022.parquet (88.48 MB)"]
    D --> F["cleaning_transformation_summary.json"]
    E --> G["03_eda_and_analysis.py (KPIs, HHI, SciPy Tests)"]
    G --> H["eda_and_analysis_results.json"]
    E --> I["FastAPI Backend (/api/filters, /api/dashboard)"]
    H --> I
    I --> J["Next.js + Recharts Dark-Mode Dashboard"]
```

1. **Ingestion & Schema Audit:** `01_profile_hmda.py` verifies identical 99-column alignment across all five CSVs and exports missingness, quantile, and IQR outlier diagnostics to `profiling_summary.json`.
2. **Cleaning & Feature Engineering:** `02_clean_and_transform.py` deduplicates `1,878` exact records, applies range gating, decodes HMDA domains, maps 29 Utah counties, and writes `utah_hmda_cleaned_transformed_2018_2022.parquet`.
3. **Statistical Aggregation:** `03_eda_and_analysis.py` computes annual KPIs, rate histograms, county growth metrics, HHI concentration, correlation matrices, and SciPy hypothesis tests into `eda_and_analysis_results.json`.
4. **Live API & UI Serving:** FastAPI caches the Parquet dataframe in memory and computes dynamic cross-filtered aggregations over `/api/dashboard` for the Next.js/Recharts web client.

## Dashboard

The interactive analytics dashboard provides housing market analysts, credit strategy teams, and executive stakeholders with full-cycle visibility into Utah's mortgage volume, rate distribution shifts, closing-cost inflation, underwriting denial thresholds, and county-level dynamics. Built with a Python FastAPI aggregation engine and a Next.js + Recharts dark-mode interface, every metric reconciles directly against the cleaned Parquet dataset.

![Utah Mortgage Lending Trends & Rate Dynamics Analysis Interactive Dashboard](dashboard/exports/dashboard_full-page.png)

The full-page dashboard canvas pairs a fixed left navigation and global filter sidebar with six top-level executive KPI cards, followed sequentially by macro volume and rate distribution charts, product mix and closing-cost comparisons, DTI denial-risk and lender concentration panels, a 10-county bar ranking with a searchable 29-county performance matrix, and verified strategic takeaways.

**Key Performance Indicators (KPIs):**
- **Total Originated Loans (`933,105`)**: Total funded mortgages (`action_taken = 1`), paired with Decision-Pool Origination Rate (`82.84%`) and Application Pull-Through Rate (`67.57%`).
- **Total Originated Volume (`\$274.77B`)**: Cumulative funded dollar volume (excluding 7 extreme non-multifamily outliers), displayed alongside Median Loan Amount (`\$255,000`) and Median Property Value (`\$405,000`).
- **Median Interest Rate & Spread (`3.500%`)**: Contractual median rate paired with Median Rate Spread (`0.272 pp` over APOR) and Median LTV (`75.8%`).
- **Decision-Pool Denial Rate (`13.94%`)**: Share of `156,995` denied applications out of `1,126,395` underwriting decisions (`action_taken` in `{1, 2, 3}`).
- **Median Total Loan Costs (`\$3,986`)**: Overall median closing costs paired with Median Origination Charges (`\$1,750`) and Discount Points usage (`33.1%`, median `\$1,664`).
- **Applicant Income & Market Structure (`\$89,000`)**: Median borrower annual income paired with Top-10 Lender Share (`46.46%`) and HHI concentration (`315.9`).

**Interactive Features & Slicers:**
- **Global Dimension Slicers**: Six backend-connected dropdown filters for `Activity Year` (`2018–2022`), `Utah Region`, `County` (`29` Utah counties), `Loan Purpose`, `Loan Type`, and `Conforming Status`, plus a one-click `Reset` control.
- **Section Anchor Navigation**: Persistent sidebar navigation jumping across Executive Summary, Trends & Rates, Product & Costs, DTI Risk & Denials, County Geography, and Insights & Recommendations.
- **Searchable 29-County Matrix**: Instant text search filtering all 29 Utah counties by county name or regional tier with tabular numeric alignment (`tabular-nums`).

**Deliverable & Access Links:**
- **Dashboard Backend Service**: [main.py](dashboard/python/backend/main.py)
- **Dashboard Frontend Component**: [DashboardView.tsx](dashboard/python/frontend/src/components/DashboardView.tsx)
- **Full-Page Dashboard Export**: [dashboard_full-page.png](dashboard/exports/dashboard_full-page.png)

## Data Visualizations

Analytical findings and executive storytelling are structured into 15 dark-themed visual slides (`Slide 01` through `Slide 15`) stored in `screenshots/`, moving systematically from business framing and data quality validation to rate-cycle evidence, risk cliffs, and prioritized action plans.

### Slide 01 — Cover & Project Scope

![Slide 01 — Cover & Project Scope](screenshots/Slide%2001.webp)

The opening cover establishes the project title (**Utah Mortgage Lending Trends & Rate Dynamics Analysis**), reporting year (`2026`), and analyst attribution (**Yohanes Dimas Pratama · Data Analyst**) against a residential Wasatch Front backdrop. It frames the study around residential and multifamily lending across Utah's housing market.

### Slide 02 — Executive Summary

![Slide 02 — Executive Summary](screenshots/Slide%2002.webp)

This summary slide highlights five headline metrics from the 2018–2022 investigation: `933,105` total originated loans (`\$274.77B`), the `270,787` origination peak in `2020` followed by a `-46.3%` contraction in `2022`, a `+163.5 bps` median rate surge (`2.990%` to `4.625%`), a `+99.1%` jump in median discount points (`\$3,135`), and a `54.41%` denial rate above `DTI >= 50%`. Together, these signals demonstrate that closing-cost inflation and underwriting thresholds reshaped demand just as strongly as headline volume swings.

### Slide 03 — Business Context & Problem Statement

![Slide 03 — Business Context & Problem Statement](screenshots/Slide%2003.webp)

This visual contrasts Utah's `2020` refinancing boom (`65.8%` market share) with the `2022` affordability squeeze, where median property values climbed `+72.1%` across the five-year span while borrowing costs escalated. It defines the core analytical challenge of separating rate-driven refinancing volatility from structural home-purchase affordability pressure.

### Slide 04 — Business Objectives & Analytical Questions

![Slide 04 — Business Objectives & Analytical Questions](screenshots/Slide%2004.webp)

Five numbered cards map the investigation's analytical pillars: origination volume trends (`01`), purchase versus refinancing shifts (`02`), interest rate and closing-cost dynamics (`03`), DTI risk and product shifts (`04`), and 29-county spatial patterns (`05`). The footer anchors these objectives to core KPIs including Originated Loans, Origination Rate, Denial Rate, Median Interest Rate, and Total Loan Costs.

### Slide 05 — Dataset Overview & Analytical Populations

![Slide 05 — Dataset Overview & Analytical Populations](screenshots/Slide%2005.webp)

Metric cards summarize the raw census scale (`1,549,537` rows, `1,067` unique LEIs, `29` Utah counties across `5` CSVs and `99` columns), while the bar chart separates three distinct analytical populations: Originated Loans (`933,105`), Purchased Loans (`165,278`), and the Decision Pool (`1,126,395`). Isolating secondary-market purchases ensures accurate underwriting approval and denial rate denominators.

### Slide 06 — Data Quality & Preparation Pipeline

![Slide 06 — Data Quality & Preparation Pipeline](screenshots/Slide%2006.webp)

A four-step pipeline traces record counts from `1,549,537` raw rows through `1,878` exact duplicate removals and numeric/FIPS validation down to `1,547,659` clean records. Lower cards quantify specific interventions—nullifying `343` invalid interest rates (max raw `20,625%`), `255` LTV values `>200%` (correcting raw mean from `110.4%` to `72.8%`), `23` extreme loan outliers, and flagging `29` non-Utah county FIPS codes.

### Slide 07 — Analytical Methodology & Approach

![Slide 07 — Analytical Methodology & Approach](screenshots/Slide%2007.webp)

This methodology diagram pairs outlier-resistant central tendency (`median` and quartiles) and strict underwriting pool denominators with longitudinal 2018–2022 aggregation and distribution-aware non-parametric testing (`Kruskal-Wallis`, `Mann-Whitney U`, `Chi-Square`, and `Spearman`). It explicitly clarifies that observational HMDA tests establish statistical associations and distribution shifts rather than direct causal claims.

### Slide 08 — Overall Performance Overview

![Slide 08 — Overall Performance Overview](screenshots/Slide%2008.webp)

Seven KPI cards synthesize cumulative 2018–2022 market performance: `\$274.77B` across `933,105` originations, an `82.84%` origination rate (`13.94%` denial rate), `67.57%` pull-through rate, `3.500%` five-year median interest rate, `\$255,000` median loan against `\$405,000` median property value, and `\$3,986` median total loan costs. The summary emphasizes that Utah's lending volume is highly rate-sensitive across monetary cycles.

### Slide 09 — Volume Cycle & Product Mix Shift

![Slide 09 — Volume Cycle & Product Mix Shift](screenshots/Slide%2009.webp)

The left trend line maps annual originations rising from `2018` to the `2020` peak before dropping `-46.3%` in `2022`, while the right grouped bar chart contrasts `2020` and `2022` product shares as refinancing contracted (`65.8%` to `34.2%`) and Non-Conforming (Jumbo) share more than tripled (`1.96%` to `6.22%`). The highlight banner also notes `Home Improvement` volume surging `+91.6%` (`2018–2022`) as homeowners tapped equity rather than replacing low-rate first mortgages.

### Slide 10 — Interest Rate Dynamics & Closing-Cost Pressure

![Slide 10 — Interest Rate Dynamics & Closing-Cost Pressure](screenshots/Slide%2010.webp)

The left panel tracks Utah's median interest rate falling from `4.875%` (`2018`) to `2.990%` (`2021`) before spiking to `4.625%` (`2022`), while the right dual-line chart reveals median total loan costs rising `+43.8%` (`\$3,806` to `\$5,474`) and discount points nearly doubling (`+99.1%` to `\$3,135`) in `2022`. Mann-Whitney U testing (`p < 0.0001`) confirms that `2022` homebuyers bore the steepest borrowing rate (`4.990%` median vs. `4.060%` for refinancing).

### Slide 11 — DTI Risk Cliff, Denial Reasons & County Geography

![Slide 11 — DTI Risk Cliff, Denial Reasons & County Geography](screenshots/Slide%2011.webp)

Three side-by-side panels illustrate the underwriting cliff at `DTI >= 50%` (`54.41%` denial rate vs. `<8.5%` below `44%` DTI), top denial reasons led by `Debt-to-Income Ratio` (`29.89%`) and `Credit History` (`21.75%`), and rising lender HHI concentration (`302.95` in `2020` to `453.42` in `2022`). Geographically, the four Wasatch Front Core counties account for `75.79%` of state originations, while expansion corridors like Utah (`+22.6%`), Washington (`+24.6%`), and Iron (`+38.4%`) outpaced Salt Lake County (`-2.1%`).

### Slide 12 — Business Insights & Strategic Implications

![Slide 12 — Business Insights & Strategic Implications](screenshots/Slide%2012.webp)

Four structured insight cards connect macro housing affordability (`+72.1%` property value growth vs. `+32.9%` applicant income growth), heightened access barriers for first-time buyers from closing costs and DTI tightening, competitive consolidation (`39.59%` Top-5 lender share in `2022`), and the associative methodological boundary of observational HMDA data.

### Slide 13 — Business Recommendations & Action Plan

![Slide 13 — Business Recommendations & Action Plan](screenshots/Slide%2013.webp)

Four prioritized strategic initiatives translate analytical findings into action: diversifying into Home Purchase, Home Improvement, and transparent rate-buydown products (`High`), deploying early DTI and credit pre-qualification screening (`High`), targeting expansion in Utah, Washington, Iron counties and the Jumbo tier (`Medium`), and establishing internal monthly rate/buydown tracking (`Operating Rhythm`) to eliminate annual aggregation blind spots.

### Slide 14 — Conclusion & Next Steps

![Slide 14 — Conclusion & Next Steps](screenshots/Slide%2014.webp)

The closing synthesis underscores credit-purpose diversification and disciplined DTI threshold management as the two primary levers for resilience in a rate-sensitive mortgage market. Three next-step cards outline operational follow-through: integrating monthly internal LOS tracking, mapping anonymized LEI codes for competitor benchmarking, and evaluating buydown ROI.

### Slide 15 — Appendix & Statistical Reference

![Slide 15 — Appendix & Statistical Reference](screenshots/Slide%2015.webp)

The technical appendix tabulates exact test statistics (`Kruskal-Wallis H = 422,950`, `Mann-Whitney U` comparisons, `Chi-Square χ² = 168,758`, and `Spearman ρ = +0.0913`), reiterates the observational scope of HMDA data, and defines core regulatory terminology (`Originated`, `Purchased`, `Decision Pool`, `DTI`, `LEI`, and `HHI`).

## Key Findings & Insights

- **Refinancing drove volume volatility while Home Purchase and Home Improvement anchored resilience:** Originations jumped from `120,624` (`2018`) to `270,787` (`2020`) as refinancing hit `65.80%` share, then dropped `-46.3%` to `132,531` in `2022` as refinancing fell to `34.21%` while Home Improvement grew `+91.6%` (`2018–2022`).
- **2022 rate tightening hit homebuyers with higher rates, widening spreads, and near-doubled discount points:** Median interest rates surged `+163.5 bps` (`2.990%` to `4.625%`), with 2022 Home Purchase loans carrying a `4.990%` median rate (`\$6,674` median closing costs) versus `4.060%` for refinancing (`p < 0.0001`).
- **Property inflation outpaced income by more than 2-to-1, fueling Jumbo expansion:** Median property values rose `+72.1%` (`\$305K` to `\$525K`) against `+32.9%` median income growth (`\$79K` to `\$105K`), pushing Non-Conforming (Jumbo) share from `1.96%` (`2020`) to `6.22%` (`2022`).
- **DTI `>= 50%` acts as the decisive underwriting cliff:** Denial rates remained flat near `8.1%–8.5%` under `44%` DTI before surging to `54.41%` at `DTI >= 50%` (`χ² = 168,758.18`, `p < 0.0001`), making Debt-to-Income Ratio (`29.89%`) the #1 denial driver.
- **Market contraction accelerated lender consolidation and regional divergence:** Top-5 lender share climbed from `31.94%` (`2020`) to `39.59%` (`2022`) as HHI rose from `302.95` to `453.42`, while growth shifted from Salt Lake (`-2.10%`) toward Utah (`+22.55%`), Washington (`+24.55%`), and Iron (`+38.43%`) counties.

| Finding | Evidence / Metric | Interpretation |
| --- | --- | --- |
| Volume Contraction in 2022 | `246,805` (`2021`) → `132,531` (`2022`), `-46.3%` | Rate-lock-in effect collapsed rate-and-term refinancing demand |
| Rate Regime Shift | Median `2.990%` (`2021`) → `4.625%` (`2022`), `+163.5 bps` | 2022 rate distribution widened sharply across `3.25%–7.50%` |
| Closing Cost & Points Surge | Median total costs `\$5,473.56` (`+43.8%`); points `\$3,135.07` (`+99.1%`) | Borrowers paid substantial upfront discount points (`ρ = +0.6834` with total costs) |
| DTI Risk Cliff | Denial rate `8.47%` (`36%–43%` DTI) → `54.41%` (`>=50%` DTI) | Tightening payment-to-income ratios pushed marginal borrowers past automated thresholds |
| Jumbo Pricing Inversion (2022) | Jumbo median `4.325%` vs. Conforming `4.740%` (`-41.5 bps`) | High-credit Jumbo borrowers secured competitive bank portfolio pricing |
| Geographic Shift | Wasatch Front `75.79%` total share; Salt Lake `-2.10%` vs. Iron `+38.43%` | Growth corridors and outer metro markets absorbed post-pandemic housing expansion |

## Reporting & Business Recommendations

While Utah's total originated dollar volume in `2022` (`\$45.38B`) remained `58.0%` higher than in `2018` (`\$28.72B`) due to property price appreciation, application pull-through fell from `69.82%` (`2021`) to `63.92%` (`2022`) as denial rates climbed back to `17.33%`. To sustain origination resilience across high-rate environments, lending teams should implement four prioritized actions:

1. **Diversify Into Home Purchase, Home Improvement, & Transparent Rate Buydowns (High Priority):** Expand Home Improvement/HELOC offerings for rate-locked homeowners (`+91.6%` segment growth) and structure transparent 2-1 or permanent buydown packages for Home Purchase borrowers facing `\$6,674` median closing costs.
2. **Deploy Pre-Application DTI Simulation & Document Completeness Screening (High Priority):** Integrate automated DTI pre-qualification checks before formal underwriting and enforce upfront verification checklists to curb avoidable denials driven by `DTI >= 50%` (`29.89%` of denials), incomplete files (`10.61%`), and unverifiable information (`7.14%`).
3. **Target High-Growth Corridors & Conservative-LTV Jumbo Products (Medium Priority):** Reallocate marketing and developer partnerships toward Utah (`+22.55%`), Washington (`+24.55%`), Cache (`+21.50%`), and Iron (`+38.43%`) counties alongside competitive Jumbo programs (`6.22%` share) anchored at conservative LTV (`~75%`).
4. **Establish Monthly Internal Rate-Lock & Points Elasticity Tracking (Medium / Ongoing):** Supplement annual HMDA reporting with monthly Loan Origination System (LOS) telemetry capturing credit scores, lock dates, and buydown pricing to eliminate annual time-aggregation bias.

## Analysis Presentation

An executive 15-slide presentation summarizes the business context, data quality verification, statistical findings, regional maps, and prioritized strategic roadmap for stakeholder briefings.

- **Presentation Scope:** Covers Cover Slide, Executive Summary, Business Context, Objectives & Questions, Dataset Scope, Data Quality Pipeline, Methodology, Overall Performance, Key Findings I–III, Business Insights, Action Plan, Conclusion, and Statistical Appendix.
- **PowerPoint Deliverable (`.pptx`):** [Utah Mortgage Lending Trends & Rate Dynamics Analysis.pptx](presentation/Utah%20Mortgage%20Lending%20Trends%20%26%20Rate%20Dynamics%20Analysis.pptx)
- **PDF Deliverable (`.pdf`):** [Utah Mortgage Lending Trends & Rate Dynamics Analysis.pdf](presentation/Utah%20Mortgage%20Lending%20Trends%20%26%20Rate%20Dynamics%20Analysis.pdf)

## Reproducibility & Execution

To reproduce the analytical pipeline and launch the interactive FastAPI + Next.js dashboard locally (ensuring the five source CSVs `utah_hmda_data_2018.csv`–`2022.csv` are present in `dataset/`), run the following steps:

1. **Install Python dependencies** in a virtual environment from the repository root:
   ```bash
   python -m venv .venv
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   # macOS/Linux: source .venv/bin/activate
   pip install -r scripts/requirements.txt
   ```
2. **Run the profiling, cleaning/transformation, and statistical analysis scripts** sequentially:
   ```bash
   python scripts/01_profile_hmda.py
   python scripts/02_clean_and_transform.py
   python scripts/03_eda_and_analysis.py
   ```
3. **Start the FastAPI backend server** (loads `dataset/utah_hmda_cleaned_transformed_2018_2022.parquet` on startup):
   ```bash
   uvicorn dashboard.python.backend.main:app --host 127.0.0.1 --port 8000
   ```
4. **Start the Next.js frontend dashboard** in a second terminal:
   ```bash
   cd dashboard/python/frontend
   npm install
   npm run dev
   ```
5. **Access the live dashboard** in a browser at `http://localhost:3000` (API health check available at `http://127.0.0.1:8000/api/health`).

## Contributing

Contributions to extend the analytical models, add post-2022 HMDA releases, or enhance dashboard visualizations are welcome through a standard pull-request workflow:

1. Fork the repository.
2. Create a feature branch for your change (`git checkout -b feature/your-feature`).
3. Make your changes and update relevant documentation.
4. Validate Python pipeline outputs and verify `npm run build` in `dashboard/python/frontend` passes cleanly.
5. Commit and push your branch to your fork.
6. Open a pull request with a clear explanation of the changes and verification steps.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## Author & Contact

**Yohanes Dimas Pratama**

- GitHub: [github.com/weztcy](https://github.com/weztcy)
- Portfolio: [yohanesdimas.com](https://yohanesdimas.com)
- LinkedIn: [linkedin.com/in/yohanes-dimas](https://www.linkedin.com/in/yohanes-dimas)
