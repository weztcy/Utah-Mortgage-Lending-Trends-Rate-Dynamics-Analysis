"""
Stage 2 & 3: Data Understanding and Profiling for Utah HMDA 2018-2022 datasets.
Reads raw CSVs from dataset/ without modifying them and outputs structured profiling JSON.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = ROOT / "dataset"
OUT_JSON = DATASET_DIR / "profiling_summary.json"

YEARS = [2018, 2019, 2020, 2021, 2022]

KEY_COLS = [
    "activity_year", "lei", "derived_msa-md", "state_code", "county_code", "census_tract",
    "conforming_loan_limit", "derived_loan_product_type", "derived_dwelling_category",
    "derived_ethnicity", "derived_race", "derived_sex",
    "action_taken", "purchaser_type", "preapproval", "loan_type", "loan_purpose",
    "lien_status", "reverse_mortgage", "open-end_line_of_credit", "business_or_commercial_purpose",
    "loan_amount", "loan_to_value_ratio", "interest_rate", "rate_spread", "hoepa_status",
    "total_loan_costs", "total_points_and_fees", "origination_charges", "discount_points", "lender_credits",
    "loan_term", "property_value", "construction_method", "occupancy_type", "total_units",
    "income", "debt_to_income_ratio", "applicant_credit_score_type",
    "applicant_age", "aus-1", "denial_reason-1",
    "tract_population", "tract_minority_population_percent",
    "ffiec_msa_md_median_family_income", "tract_to_msa_income_percentage",
]

NUMERIC_CANDIDATES = [
    "loan_amount", "loan_to_value_ratio", "interest_rate", "rate_spread",
    "total_loan_costs", "total_points_and_fees", "origination_charges",
    "discount_points", "lender_credits", "loan_term", "property_value",
    "income", "tract_population", "tract_minority_population_percent",
    "ffiec_msa_md_median_family_income", "tract_to_msa_income_percentage",
]

CAT_CANDIDATES = [
    "state_code", "conforming_loan_limit", "derived_loan_product_type",
    "derived_dwelling_category", "action_taken", "loan_type", "loan_purpose",
    "lien_status", "reverse_mortgage", "open-end_line_of_credit",
    "business_or_commercial_purpose", "occupancy_type", "hoepa_status",
    "debt_to_income_ratio", "applicant_age", "denial_reason-1",
    "derived_race", "derived_ethnicity", "derived_sex", "county_code",
]


def main() -> None:
    file_stats = []
    dfs = []
    all_headers = {}

    for yr in YEARS:
        fpath = DATASET_DIR / f"utah_hmda_data_{yr}.csv"
        df = pd.read_csv(fpath, low_memory=False, dtype=str)
        all_headers[yr] = list(df.columns)
        file_stats.append({
            "year": yr,
            "file": fpath.name,
            "size_bytes": fpath.stat().st_size,
            "rows": int(len(df)),
            "cols": int(df.shape[1]),
            "exact_duplicates": int(df.duplicated().sum()),
            "distinct_lei": int(df["lei"].nunique(dropna=True)),
            "distinct_counties": int(df["county_code"].nunique(dropna=True)),
            "state_codes": df["state_code"].value_counts(dropna=False).to_dict(),
        })
        dfs.append(df)

    header_match = all(all_headers[y] == all_headers[YEARS[0]] for y in YEARS)
    full = pd.concat(dfs, ignore_index=True)
    total_rows = int(len(full))

    # Missingness & Exempt/NA inspection for all 99 columns
    col_profile = {}
    for col in full.columns:
        s = full[col]
        na_str = int((s == "NA").sum())
        exempt_str = int((s == "Exempt").sum())
        null_cnt = int(s.isna().sum())
        effective_missing = na_str + exempt_str + null_cnt
        col_profile[col] = {
            "null_count": null_cnt,
            "na_string_count": na_str,
            "exempt_count": exempt_str,
            "effective_missing_count": effective_missing,
            "effective_missing_pct": round(effective_missing / total_rows * 100, 4),
            "nunique_raw": int(s.nunique(dropna=True)),
        }

    # Numeric distributions (after coercing NA/Exempt)
    num_stats = {}
    for col in NUMERIC_CANDIDATES:
        s_num = pd.to_numeric(full[col], errors="coerce")
        valid = s_num.dropna()
        q = valid.quantile([0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99]).to_dict() if len(valid) else {}
        iqr = (q[0.75] - q[0.25]) if q else np.nan
        upper_iqr = q[0.75] + 1.5 * iqr if q else np.nan
        lower_iqr = q[0.25] - 1.5 * iqr if q else np.nan
        outlier_iqr = int(((valid < lower_iqr) | (valid > upper_iqr)).sum()) if q else 0
        num_stats[col] = {
            "valid_count": int(len(valid)),
            "valid_pct": round(len(valid) / total_rows * 100, 2),
            "non_positive_count": int((valid <= 0).sum()),
            "negative_count": int((valid < 0).sum()),
            "mean": round(float(valid.mean()), 4) if len(valid) else None,
            "std": round(float(valid.std()), 4) if len(valid) else None,
            "min": float(valid.min()) if len(valid) else None,
            "p01": round(float(q[0.01]), 4) if q else None,
            "p05": round(float(q[0.05]), 4) if q else None,
            "p25": round(float(q[0.25]), 4) if q else None,
            "median": round(float(q[0.5]), 4) if q else None,
            "p75": round(float(q[0.75]), 4) if q else None,
            "p95": round(float(q[0.95]), 4) if q else None,
            "p99": round(float(q[0.99]), 4) if q else None,
            "max": float(valid.max()) if len(valid) else None,
            "iqr_outlier_count": outlier_iqr,
            "iqr_outlier_pct": round(outlier_iqr / len(valid) * 100, 2) if len(valid) else 0.0,
        }

    # Categorical distributions
    cat_stats = {}
    for col in CAT_CANDIDATES:
        vc = full[col].fillna("<NULL>").value_counts()
        cat_stats[col] = {str(k): int(v) for k, v in vc.head(35).items()}

    # Global duplicate check
    global_exact_dup = int(full.duplicated().sum())

    # Year-by-year action_taken and interest_rate sanity
    yr_action = pd.crosstab(full["activity_year"], full["action_taken"]).to_dict()
    yr_purpose = pd.crosstab(full["activity_year"], full["loan_purpose"]).to_dict()

    out = {
        "total_rows": total_rows,
        "total_cols": int(full.shape[1]),
        "headers_identical_across_years": header_match,
        "global_exact_duplicates": global_exact_dup,
        "file_stats": file_stats,
        "column_profile": col_profile,
        "numeric_stats": num_stats,
        "categorical_stats": cat_stats,
        "year_x_action_taken": {str(k): {str(y): int(c) for y, c in v.items()} for k, v in yr_action.items()},
        "year_x_loan_purpose": {str(k): {str(y): int(c) for y, c in v.items()} for k, v in yr_purpose.items()},
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Saved profiling summary to {OUT_JSON} (total_rows={total_rows:,}, global_exact_dups={global_exact_dup:,})")


if __name__ == "__main__":
    main()
