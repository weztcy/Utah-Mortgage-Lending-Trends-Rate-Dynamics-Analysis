"""
Stage 4 & 5: Data Cleaning and Data Transformation for Utah HMDA 2018-2022.
Preserves raw CSVs in dataset/ and produces:
- dataset/utah_hmda_cleaned_transformed_2018_2022.parquet
- dataset/cleaning_transformation_summary.json
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = ROOT / "dataset"
OUT_PARQUET = DATASET_DIR / "utah_hmda_cleaned_transformed_2018_2022.parquet"
OUT_SUMMARY = DATASET_DIR / "cleaning_transformation_summary.json"

YEARS = [2018, 2019, 2020, 2021, 2022]

UTAH_COUNTIES = {
    "49001": "Beaver",
    "49003": "Box Elder",
    "49005": "Cache",
    "49007": "Carbon",
    "49009": "Daggett",
    "49011": "Davis",
    "49013": "Duchesne",
    "49015": "Emery",
    "49017": "Garfield",
    "49019": "Grand",
    "49021": "Iron",
    "49023": "Juab",
    "49025": "Kane",
    "49027": "Millard",
    "49029": "Morgan",
    "49031": "Piute",
    "49033": "Rich",
    "49035": "Salt Lake",
    "49037": "San Juan",
    "49039": "Sanpete",
    "49041": "Sevier",
    "49043": "Summit",
    "49045": "Tooele",
    "49047": "Uintah",
    "49049": "Utah",
    "49051": "Wasatch",
    "49053": "Washington",
    "49055": "Wayne",
    "49057": "Weber",
}

WASATCH_FRONT_CORE = {"Salt Lake", "Utah", "Davis", "Weber"}
HIGH_GROWTH_METRO_RESORT = {"Washington", "Cache", "Tooele", "Summit", "Wasatch", "Iron", "Box Elder"}

ACTION_TAKEN_MAP = {
    "1": "Loan Originated",
    "2": "Approved Not Accepted",
    "3": "Application Denied",
    "4": "Application Withdrawn",
    "5": "File Closed Incomplete",
    "6": "Purchased Loan",
    "7": "Preapproval Denied",
    "8": "Preapproval Approved Not Accepted",
}

LOAN_PURPOSE_MAP = {
    "1": "Home Purchase",
    "2": "Home Improvement",
    "31": "Refinancing",
    "32": "Cash-Out Refinancing",
    "4": "Other Purpose",
    "5": "Not Applicable",
}

LOAN_TYPE_MAP = {
    "1": "Conventional",
    "2": "FHA",
    "3": "VA",
    "4": "FSA/RHS",
}

LIEN_STATUS_MAP = {"1": "First Lien", "2": "Subordinate Lien"}
OCCUPANCY_MAP = {"1": "Principal Residence", "2": "Second Residence", "3": "Investment Property"}
CONFORMING_MAP = {"C": "Conforming", "NC": "Non-Conforming (Jumbo)", "U": "Undetermined"}

DENIAL_REASON_MAP = {
    "1": "Debt-to-Income Ratio",
    "2": "Employment History",
    "3": "Credit History",
    "4": "Collateral",
    "5": "Insufficient Cash",
    "6": "Unverifiable Information",
    "7": "Credit Application Incomplete",
    "8": "Mortgage Insurance Denied",
    "9": "Other",
    "10": "Not Applicable",
    "1111": "Exempt",
}

KEEP_RAW_COLS = [
    "activity_year", "lei", "derived_msa-md", "state_code", "county_code", "census_tract",
    "conforming_loan_limit", "derived_loan_product_type", "derived_dwelling_category",
    "derived_ethnicity", "derived_race", "derived_sex",
    "action_taken", "purchaser_type", "preapproval", "loan_type", "loan_purpose",
    "lien_status", "reverse_mortgage", "open-end_line_of_credit", "business_or_commercial_purpose",
    "loan_amount", "loan_to_value_ratio", "interest_rate", "rate_spread", "hoepa_status",
    "total_loan_costs", "origination_charges", "discount_points", "lender_credits",
    "loan_term", "property_value", "construction_method", "occupancy_type", "total_units",
    "income", "debt_to_income_ratio", "applicant_credit_score_type",
    "applicant_age", "aus-1", "denial_reason-1",
    "tract_population", "tract_minority_population_percent",
    "ffiec_msa_md_median_family_income", "tract_to_msa_income_percentage",
]


def map_dti(val: str | float) -> tuple[float, str]:
    if not isinstance(val, str) or val in ("NA", "Exempt", ""):
        return np.nan, "Missing / Exempt"
    if val == "<20%":
        return 15.0, "<20%"
    if val == "20%-<30%":
        return 25.0, "20%-<30%"
    if val == "30%-<36%":
        return 33.0, "30%-<36%"
    if val == "50%-60%":
        return 55.0, ">=50%"
    if val == ">60%":
        return 65.0, ">=50%"
    try:
        num = float(val)
        if 36 <= num <= 43:
            return num, "36%-43%"
        if 44 <= num <= 49:
            return num, "44%-49%"
        return num, "Other"
    except ValueError:
        return np.nan, "Missing / Exempt"


def main() -> None:
    dfs = []
    for yr in YEARS:
        fpath = DATASET_DIR / f"utah_hmda_data_{yr}.csv"
        dfs.append(pd.read_csv(fpath, low_memory=False, dtype=str))
    raw_df = pd.concat(dfs, ignore_index=True)
    raw_rows = int(len(raw_df))

    # 1. Remove exact full-row duplicates across all 99 columns
    dup_mask = raw_df.duplicated(keep="first")
    exact_dups_removed = int(dup_mask.sum())
    df = raw_df.loc[~dup_mask, KEEP_RAW_COLS].copy()
    after_dedup_rows = int(len(df))

    # 2. Standardize special codes and clean numeric columns
    df["activity_year"] = df["activity_year"].astype("int32")

    # County cleaning
    raw_county_missing = int(df["county_code"].isna().sum())
    non_utah_county_mask = df["county_code"].notna() & ~df["county_code"].isin(UTAH_COUNTIES.keys())
    non_utah_county_count = int(non_utah_county_mask.sum())
    df["is_valid_utah_county"] = df["county_code"].isin(UTAH_COUNTIES.keys())
    df["county_name"] = df["county_code"].map(UTAH_COUNTIES).fillna("Unknown / Non-Utah")

    def assign_region(cname: str) -> str:
        if cname in WASATCH_FRONT_CORE:
            return "Wasatch Front Core"
        if cname in HIGH_GROWTH_METRO_RESORT:
            return "High-Growth & Metro Ring"
        if cname == "Unknown / Non-Utah":
            return "Unknown / Non-Utah"
        return "Rural & Non-Metro"

    df["utah_region"] = df["county_name"].map(assign_region)

    # Numeric parsing
    loan_amt_raw = pd.to_numeric(df["loan_amount"], errors="coerce")
    extreme_loan_mask = loan_amt_raw > 500_000_000
    extreme_loan_count = int(extreme_loan_mask.sum())
    # Also flag single-family > 20M as implausible clerical outlier
    sf_extreme_mask = (
        df["derived_dwelling_category"].str.startswith("Single Family", na=False)
        & (loan_amt_raw > 20_000_000)
    )
    sf_extreme_count = int(sf_extreme_mask.sum())
    df["is_extreme_loan_outlier"] = extreme_loan_mask | sf_extreme_mask
    df["loan_amount_usd"] = loan_amt_raw.where(~df["is_extreme_loan_outlier"], np.nan)

    ir_raw = pd.to_numeric(df["interest_rate"], errors="coerce")
    ir_invalid_mask = ir_raw.notna() & ((ir_raw <= 0) | (ir_raw > 25))
    ir_invalid_count = int(ir_invalid_mask.sum())
    df["interest_rate_clean"] = ir_raw.where((ir_raw > 0) & (ir_raw <= 25), np.nan)

    rs_raw = pd.to_numeric(df["rate_spread"], errors="coerce")
    rs_invalid_mask = rs_raw.notna() & ((rs_raw < -10) | (rs_raw > 25))
    rs_invalid_count = int(rs_invalid_mask.sum())
    df["rate_spread_clean"] = rs_raw.where((rs_raw >= -10) & (rs_raw <= 25), np.nan)

    ltv_raw = pd.to_numeric(df["loan_to_value_ratio"], errors="coerce")
    ltv_invalid_mask = ltv_raw.notna() & ((ltv_raw <= 0) | (ltv_raw > 200))
    ltv_invalid_count = int(ltv_invalid_mask.sum())
    df["ltv_clean"] = ltv_raw.where((ltv_raw > 0) & (ltv_raw <= 200), np.nan)

    pv_raw = pd.to_numeric(df["property_value"], errors="coerce")
    pv_invalid_mask = pv_raw.notna() & ((pv_raw <= 0) | (pv_raw > 500_000_000))
    pv_invalid_count = int(pv_invalid_mask.sum())
    df["property_value_usd"] = pv_raw.where((pv_raw > 0) & (pv_raw <= 500_000_000), np.nan)

    inc_raw = pd.to_numeric(df["income"], errors="coerce")
    inc_nonpos_mask = inc_raw.notna() & (inc_raw <= 0)
    inc_nonpos_count = int(inc_nonpos_mask.sum())
    inc_extreme_mask = inc_raw.notna() & (inc_raw > 50_000)  # > $50M/yr
    inc_extreme_count = int(inc_extreme_mask.sum())
    df["income_clean_k"] = inc_raw.where((inc_raw > 0) & (inc_raw <= 50_000), np.nan)
    df["income_usd"] = df["income_clean_k"] * 1000.0

    for col, out_col in [
        ("total_loan_costs", "total_loan_costs_usd"),
        ("origination_charges", "origination_charges_usd"),
        ("discount_points", "discount_points_usd"),
        ("lender_credits", "lender_credits_usd"),
    ]:
        s = pd.to_numeric(df[col], errors="coerce")
        df[out_col] = s.where(s >= 0, np.nan)

    lt_raw = pd.to_numeric(df["loan_term"], errors="coerce")
    lt_invalid_mask = lt_raw.notna() & ((lt_raw <= 0) | (lt_raw > 600))
    lt_invalid_count = int(lt_invalid_mask.sum())
    df["loan_term_months"] = lt_raw.where((lt_raw > 0) & (lt_raw <= 600), np.nan)

    for col in [
        "tract_population",
        "tract_minority_population_percent",
        "ffiec_msa_md_median_family_income",
        "tract_to_msa_income_percentage",
    ]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Age & special sentinel cleaning
    df["applicant_age_clean"] = df["applicant_age"].replace({"8888": "Not Applicable", "9999": "Unknown"})

    # DTI mapping (vectorized via unique values)
    unique_dti = df["debt_to_income_ratio"].fillna("Missing").unique()
    dti_mid_map = {}
    dti_bkt_map = {}
    for val in unique_dti:
        mid, bkt = map_dti(val if val != "Missing" else np.nan)
        dti_mid_map[val] = mid
        dti_bkt_map[val] = bkt
    dti_filled = df["debt_to_income_ratio"].fillna("Missing")
    df["dti_midpoint"] = dti_filled.map(dti_mid_map).astype("float64")
    df["dti_bucket"] = dti_filled.map(dti_bkt_map)

    # Decoded labels
    df["action_taken_label"] = df["action_taken"].map(ACTION_TAKEN_MAP).fillna("Unknown")
    df["loan_purpose_label"] = df["loan_purpose"].map(LOAN_PURPOSE_MAP).fillna("Unknown")
    df["loan_purpose_group"] = np.select(
        [
            df["loan_purpose"] == "1",
            df["loan_purpose"].isin(["31", "32"]),
            df["loan_purpose"].isin(["2", "4", "5"]),
        ],
        ["Home Purchase", "Refinance (All)", "Home Improvement & Other"],
        default="Unknown",
    )
    df["loan_type_label"] = df["loan_type"].map(LOAN_TYPE_MAP).fillna("Unknown")
    df["lien_status_label"] = df["lien_status"].map(LIEN_STATUS_MAP).fillna("Unknown")
    df["occupancy_type_label"] = df["occupancy_type"].map(OCCUPANCY_MAP).fillna("Unknown")
    df["conforming_label"] = df["conforming_loan_limit"].map(CONFORMING_MAP).fillna("Undetermined")
    df["denial_reason_1_label"] = df["denial_reason-1"].map(DENIAL_REASON_MAP).fillna("Unknown")

    # Analytical pool flags
    df["is_originated"] = df["action_taken"] == "1"
    df["is_purchased"] = df["action_taken"] == "6"
    df["is_decision_pool"] = df["action_taken"].isin(["1", "2", "3"])
    df["is_application_pool"] = df["action_taken"].isin(["1", "2", "3", "4", "5"])
    df["is_denied"] = df["action_taken"] == "3"

    # Feature engineering
    df["loan_to_income_ratio"] = np.where(
        df["income_usd"].notna() & (df["income_usd"] > 0) & df["loan_amount_usd"].notna(),
        df["loan_amount_usd"] / df["income_usd"],
        np.nan,
    )
    df["total_cost_pct_of_loan"] = np.where(
        df["total_loan_costs_usd"].notna() & df["loan_amount_usd"].notna() & (df["loan_amount_usd"] > 0),
        (df["total_loan_costs_usd"] / df["loan_amount_usd"]) * 100.0,
        np.nan,
    )
    df["origination_cost_bps"] = np.where(
        df["origination_charges_usd"].notna() & df["loan_amount_usd"].notna() & (df["loan_amount_usd"] > 0),
        (df["origination_charges_usd"] / df["loan_amount_usd"]) * 10000.0,
        np.nan,
    )
    df["is_high_dti"] = df["dti_midpoint"] >= 44.0
    df["is_high_ltv"] = df["ltv_clean"] > 80.0
    df["is_affordable_tract"] = df["tract_to_msa_income_percentage"] < 80.0

    # Save parquet
    df.to_parquet(OUT_PARQUET, index=False)

    # Summary statistics for Stage 4 & 5 documentation
    summary = {
        "raw_rows": raw_rows,
        "exact_duplicates_removed": exact_dups_removed,
        "cleaned_rows": after_dedup_rows,
        "cleaned_cols": int(df.shape[1]),
        "parquet_size_mb": round(OUT_PARQUET.stat().st_size / (1024 * 1024), 2),
        "cleaning_interventions": {
            "exact_duplicates_removed": exact_dups_removed,
            "missing_county_code_rows": raw_county_missing,
            "non_utah_county_code_rows": non_utah_county_count,
            "extreme_loan_amount_outliers_nulled": {
                "over_500m": extreme_loan_count,
                "single_family_over_20m": sf_extreme_count,
                "total_flagged": int(df["is_extreme_loan_outlier"].sum()),
            },
            "invalid_interest_rate_nulled": ir_invalid_count,
            "invalid_rate_spread_nulled": rs_invalid_count,
            "invalid_ltv_nulled": ltv_invalid_count,
            "invalid_property_value_nulled": pv_invalid_count,
            "non_positive_income_nulled": inc_nonpos_count,
            "extreme_income_over_50m_nulled": inc_extreme_count,
            "invalid_loan_term_nulled": lt_invalid_count,
        },
        "before_after_comparison": {
            "interest_rate": {
                "raw_valid": int(ir_raw.notna().sum()),
                "raw_mean": round(float(ir_raw.mean()), 4),
                "raw_max": float(ir_raw.max()),
                "clean_valid": int(df["interest_rate_clean"].notna().sum()),
                "clean_mean": round(float(df["interest_rate_clean"].mean()), 4),
                "clean_median": round(float(df["interest_rate_clean"].median()), 4),
                "clean_max": float(df["interest_rate_clean"].max()),
            },
            "loan_to_value_ratio": {
                "raw_valid": int(ltv_raw.notna().sum()),
                "raw_mean": round(float(ltv_raw.mean()), 4),
                "raw_max": float(ltv_raw.max()),
                "clean_valid": int(df["ltv_clean"].notna().sum()),
                "clean_mean": round(float(df["ltv_clean"].mean()), 4),
                "clean_median": round(float(df["ltv_clean"].median()), 4),
                "clean_max": float(df["ltv_clean"].max()),
            },
            "loan_amount": {
                "raw_valid": int(loan_amt_raw.notna().sum()),
                "raw_mean": round(float(loan_amt_raw.mean()), 2),
                "raw_max": float(loan_amt_raw.max()),
                "clean_valid": int(df["loan_amount_usd"].notna().sum()),
                "clean_mean": round(float(df["loan_amount_usd"].mean()), 2),
                "clean_median": round(float(df["loan_amount_usd"].median()), 2),
                "clean_max": float(df["loan_amount_usd"].max()),
            },
            "income_k": {
                "raw_valid": int(inc_raw.notna().sum()),
                "raw_mean": round(float(inc_raw.mean()), 2),
                "raw_min": float(inc_raw.min()),
                "raw_max": float(inc_raw.max()),
                "clean_valid": int(df["income_clean_k"].notna().sum()),
                "clean_mean": round(float(df["income_clean_k"].mean()), 2),
                "clean_median": round(float(df["income_clean_k"].median()), 2),
                "clean_min": float(df["income_clean_k"].min()),
                "clean_max": float(df["income_clean_k"].max()),
            },
        },
        "pool_counts": {
            "total_records": int(len(df)),
            "originated_loans": int(df["is_originated"].sum()),
            "purchased_loans": int(df["is_purchased"].sum()),
            "decision_pool_1_2_3": int(df["is_decision_pool"].sum()),
            "application_pool_1_to_5": int(df["is_application_pool"].sum()),
            "denied_applications": int(df["is_denied"].sum()),
        },
    }
    OUT_SUMMARY.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Saved cleaned dataset to {OUT_PARQUET} ({summary['parquet_size_mb']} MB, {after_dedup_rows:,} rows)")


if __name__ == "__main__":
    main()
