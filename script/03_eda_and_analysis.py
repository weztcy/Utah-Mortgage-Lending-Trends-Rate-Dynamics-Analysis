"""
Stage 6 & 7: Exploratory Data Analysis (EDA) and Core Statistical Data Analysis
for Utah Mortgage Lending Trends & Rate Dynamics Analysis (2018-2022).
Reads: dataset/utah_hmda_cleaned_transformed_2018_2022.parquet
Writes: dataset/eda_and_analysis_results.json
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = ROOT / "dataset"
IN_PARQUET = DATASET_DIR / "utah_hmda_cleaned_transformed_2018_2022.parquet"
OUT_JSON = DATASET_DIR / "eda_and_analysis_results.json"


def summarize_series(s: pd.Series) -> dict:
    v = s.dropna()
    if len(v) == 0:
        return {"n": 0}
    return {
        "n": int(len(v)),
        "mean": round(float(v.mean()), 4),
        "std": round(float(v.std()), 4),
        "min": round(float(v.min()), 4),
        "p10": round(float(v.quantile(0.10)), 4),
        "p25": round(float(v.quantile(0.25)), 4),
        "median": round(float(v.median()), 4),
        "p75": round(float(v.quantile(0.75)), 4),
        "p90": round(float(v.quantile(0.90)), 4),
        "max": round(float(v.max()), 4),
        "skewness": round(float(stats.skew(v)), 4),
    }


def main() -> None:
    df = pd.read_parquet(IN_PARQUET)
    orig = df[df["is_originated"]].copy()
    dec = df[df["is_decision_pool"]].copy()
    app = df[df["is_application_pool"]].copy()

    # 1. Overall KPIs & Annual Trends (2018-2022)
    annual_trends = []
    for yr, grp in df.groupby("activity_year"):
        g_orig = grp[grp["is_originated"]]
        g_dec = grp[grp["is_decision_pool"]]
        g_app = grp[grp["is_application_pool"]]
        g_pur = grp[grp["is_purchased"]]
        g_den = grp[grp["is_denied"]]

        pur_orig = g_orig[g_orig["loan_purpose"] == "1"]
        refi_orig = g_orig[g_orig["loan_purpose"].isin(["31", "32"])]
        conv_orig = g_orig[g_orig["loan_type"] == "1"]
        fha_orig = g_orig[g_orig["loan_type"] == "2"]
        va_orig = g_orig[g_orig["loan_type"] == "3"]

        annual_trends.append({
            "year": int(yr),
            "total_records": int(len(grp)),
            "applications_excl_purchased": int(len(g_app)),
            "purchased_loans": int(len(g_pur)),
            "originated_count": int(len(g_orig)),
            "originated_volume_usd": round(float(g_orig["loan_amount_usd"].sum()), 2),
            "decision_pool_count": int(len(g_dec)),
            "denied_count": int(len(g_den)),
            "approval_rate_decision_pct": round(float((len(g_orig) + (g_dec["action_taken"] == "2").sum()) / len(g_dec) * 100), 2) if len(g_dec) else None,
            "origination_rate_decision_pct": round(float(len(g_orig) / len(g_dec) * 100), 2) if len(g_dec) else None,
            "denial_rate_decision_pct": round(float(len(g_den) / len(g_dec) * 100), 2) if len(g_dec) else None,
            "pull_through_app_pct": round(float(len(g_orig) / len(g_app) * 100), 2) if len(g_app) else None,
            "median_loan_amount_usd": round(float(g_orig["loan_amount_usd"].median()), 2),
            "mean_loan_amount_usd": round(float(g_orig["loan_amount_usd"].mean()), 2),
            "median_property_value_usd": round(float(g_orig["property_value_usd"].median()), 2),
            "median_income_usd": round(float(g_orig["income_usd"].median()), 2),
            "median_interest_rate_pct": round(float(g_orig["interest_rate_clean"].median()), 4),
            "mean_interest_rate_pct": round(float(g_orig["interest_rate_clean"].mean()), 4),
            "p25_interest_rate_pct": round(float(g_orig["interest_rate_clean"].quantile(0.25)), 4),
            "p75_interest_rate_pct": round(float(g_orig["interest_rate_clean"].quantile(0.75)), 4),
            "median_rate_spread": round(float(g_orig["rate_spread_clean"].median()), 4),
            "mean_rate_spread": round(float(g_orig["rate_spread_clean"].mean()), 4),
            "median_ltv_pct": round(float(g_orig["ltv_clean"].median()), 2),
            "mean_ltv_pct": round(float(g_orig["ltv_clean"].mean()), 2),
            "median_dti_midpoint": round(float(g_orig["dti_midpoint"].median()), 2),
            "median_total_loan_costs_usd": round(float(g_orig["total_loan_costs_usd"].median()), 2),
            "median_origination_charges_usd": round(float(g_orig["origination_charges_usd"].median()), 2),
            "discount_points_usage_pct": round(float(g_orig["discount_points_usd"].notna().mean() * 100), 2),
            "median_discount_points_usd": round(float(g_orig["discount_points_usd"].median()), 2),
            "purchase_orig_count": int(len(pur_orig)),
            "purchase_orig_share_pct": round(float(len(pur_orig) / len(g_orig) * 100), 2),
            "refi_orig_count": int(len(refi_orig)),
            "refi_orig_share_pct": round(float(len(refi_orig) / len(g_orig) * 100), 2),
            "conv_orig_share_pct": round(float(len(conv_orig) / len(g_orig) * 100), 2),
            "fha_orig_share_pct": round(float(len(fha_orig) / len(g_orig) * 100), 2),
            "va_orig_share_pct": round(float(len(va_orig) / len(g_orig) * 100), 2),
            "jumbo_orig_share_pct": round(float((g_orig["conforming_loan_limit"] == "NC").mean() * 100), 2),
            "distinct_lenders_originating": int(g_orig["lei"].nunique()),
        })

    # 2. Purpose x Year Breakdown (Originations & Rates)
    purpose_year = []
    for (yr, purp), grp in orig.groupby(["activity_year", "loan_purpose_label"]):
        purpose_year.append({
            "year": int(yr),
            "loan_purpose": purp,
            "originated_count": int(len(grp)),
            "originated_volume_usd": round(float(grp["loan_amount_usd"].sum()), 2),
            "median_loan_amount_usd": round(float(grp["loan_amount_usd"].median()), 2),
            "median_interest_rate_pct": round(float(grp["interest_rate_clean"].median()), 4) if grp["interest_rate_clean"].notna().any() else None,
            "mean_interest_rate_pct": round(float(grp["interest_rate_clean"].mean()), 4) if grp["interest_rate_clean"].notna().any() else None,
            "median_rate_spread": round(float(grp["rate_spread_clean"].median()), 4) if grp["rate_spread_clean"].notna().any() else None,
            "median_ltv_pct": round(float(grp["ltv_clean"].median()), 2) if grp["ltv_clean"].notna().any() else None,
            "median_total_loan_costs_usd": round(float(grp["total_loan_costs_usd"].median()), 2) if grp["total_loan_costs_usd"].notna().any() else None,
        })

    # 3. Loan Type x Year Breakdown (Originations + Denial Rates)
    loan_type_year = []
    for (yr, lt), grp in dec.groupby(["activity_year", "loan_type_label"]):
        g_o = grp[grp["is_originated"]]
        g_d = grp[grp["is_denied"]]
        loan_type_year.append({
            "year": int(yr),
            "loan_type": lt,
            "decision_pool_count": int(len(grp)),
            "originated_count": int(len(g_o)),
            "denied_count": int(len(g_d)),
            "denial_rate_pct": round(float(len(g_d) / len(grp) * 100), 2),
            "originated_volume_usd": round(float(g_o["loan_amount_usd"].sum()), 2),
            "median_interest_rate_pct": round(float(g_o["interest_rate_clean"].median()), 4) if g_o["interest_rate_clean"].notna().any() else None,
            "median_ltv_pct": round(float(g_o["ltv_clean"].median()), 2) if g_o["ltv_clean"].notna().any() else None,
            "median_loan_amount_usd": round(float(g_o["loan_amount_usd"].median()), 2) if len(g_o) else None,
        })

    # 4. Conforming vs Non-Conforming (Jumbo) x Year
    conforming_year = []
    for (yr, conf), grp in orig[orig["conforming_label"].isin(["Conforming", "Non-Conforming (Jumbo)"])].groupby(["activity_year", "conforming_label"]):
        conforming_year.append({
            "year": int(yr),
            "conforming_status": conf,
            "originated_count": int(len(grp)),
            "originated_volume_usd": round(float(grp["loan_amount_usd"].sum()), 2),
            "median_loan_amount_usd": round(float(grp["loan_amount_usd"].median()), 2),
            "median_interest_rate_pct": round(float(grp["interest_rate_clean"].median()), 4),
            "median_ltv_pct": round(float(grp["ltv_clean"].median()), 2),
        })

    # 5. County-level summary (29 Utah counties, overall + 2018 vs 2020 vs 2022)
    utah_orig = orig[orig["is_valid_utah_county"]].copy()
    utah_dec = dec[dec["is_valid_utah_county"]].copy()
    county_summary = []
    for cname, grp in utah_orig.groupby("county_name"):
        d_grp = utah_dec[utah_dec["county_name"] == cname]
        by_yr = grp.groupby("activity_year").size().to_dict()
        rate_by_yr = grp.groupby("activity_year")["interest_rate_clean"].median().to_dict()
        loan_by_yr = grp.groupby("activity_year")["loan_amount_usd"].median().to_dict()
        c_2018 = int(by_yr.get(2018, 0))
        c_2022 = int(by_yr.get(2022, 0))
        county_summary.append({
            "county_name": cname,
            "utah_region": grp["utah_region"].iloc[0],
            "total_originated": int(len(grp)),
            "total_volume_usd": round(float(grp["loan_amount_usd"].sum()), 2),
            "share_of_utah_originations_pct": round(float(len(grp) / len(utah_orig) * 100), 2),
            "median_loan_amount_usd": round(float(grp["loan_amount_usd"].median()), 2),
            "median_property_value_usd": round(float(grp["property_value_usd"].median()), 2),
            "median_income_usd": round(float(grp["income_usd"].median()), 2),
            "median_interest_rate_pct": round(float(grp["interest_rate_clean"].median()), 4),
            "median_ltv_pct": round(float(grp["ltv_clean"].median()), 2),
            "denial_rate_pct": round(float((d_grp["is_denied"]).mean() * 100), 2) if len(d_grp) else None,
            "orig_2018": c_2018,
            "orig_2020": int(by_yr.get(2020, 0)),
            "orig_2022": c_2022,
            "change_2018_2022_pct": round((c_2022 - c_2018) / c_2018 * 100, 2) if c_2018 else None,
            "median_loan_2018_usd": round(float(loan_by_yr.get(2018, np.nan)), 2) if 2018 in loan_by_yr else None,
            "median_loan_2022_usd": round(float(loan_by_yr.get(2022, np.nan)), 2) if 2022 in loan_by_yr else None,
            "median_rate_2020_pct": round(float(rate_by_yr.get(2020, np.nan)), 4) if 2020 in rate_by_yr else None,
            "median_rate_2022_pct": round(float(rate_by_yr.get(2022, np.nan)), 4) if 2022 in rate_by_yr else None,
        })
    county_summary.sort(key=lambda x: x["total_originated"], reverse=True)

    # 6. DTI Bucket & Denial Analysis
    dti_denial = []
    for bkt, grp in dec.groupby("dti_bucket"):
        dti_denial.append({
            "dti_bucket": bkt,
            "decision_pool_count": int(len(grp)),
            "originated_count": int(grp["is_originated"].sum()),
            "denied_count": int(grp["is_denied"].sum()),
            "denial_rate_pct": round(float(grp["is_denied"].mean() * 100), 2),
            "median_interest_rate_pct": round(float(grp.loc[grp["is_originated"], "interest_rate_clean"].median()), 4)
            if grp.loc[grp["is_originated"], "interest_rate_clean"].notna().any() else None,
        })

    # Denial Reasons by Year
    denied = df[df["is_denied"]].copy()
    denial_reasons = []
    for reason, grp in denied.groupby("denial_reason_1_label"):
        by_yr = grp.groupby("activity_year").size().to_dict()
        denial_reasons.append({
            "denial_reason": reason,
            "total_denied": int(len(grp)),
            "share_of_denials_pct": round(float(len(grp) / len(denied) * 100), 2),
            "by_year": {str(y): int(by_yr.get(y, 0)) for y in range(2018, 2023)},
        })
    denial_reasons.sort(key=lambda x: x["total_denied"], reverse=True)

    # 7. Lender concentration (HHI & Top 10 share by year)
    lender_concentration = []
    for yr, grp in orig.groupby("activity_year"):
        shares = grp["lei"].value_counts(normalize=True)
        hhi = float((shares * 100).pow(2).sum())
        lender_concentration.append({
            "year": int(yr),
            "distinct_originating_lenders": int(len(shares)),
            "top_5_share_pct": round(float(shares.head(5).sum() * 100), 2),
            "top_10_share_pct": round(float(shares.head(10).sum() * 100), 2),
            "hhi_index": round(hhi, 2),
        })

    # 8. Univariate & Distribution Stats (EDA)
    univariate = {
        col: summarize_series(orig[col])
        for col in [
            "loan_amount_usd", "property_value_usd", "income_usd",
            "interest_rate_clean", "rate_spread_clean", "ltv_clean",
            "dti_midpoint", "total_loan_costs_usd", "origination_charges_usd",
            "discount_points_usd", "loan_to_income_ratio", "origination_cost_bps",
        ]
    }

    # Interest rate histogram bins (0.5% steps from 1.5% to 9.0%) for 2020 vs 2021 vs 2022
    rate_bins = np.arange(1.5, 9.5, 0.25)
    rate_hist = {}
    for yr in [2018, 2019, 2020, 2021, 2022]:
        vals = orig.loc[(orig["activity_year"] == yr) & orig["interest_rate_clean"].notna(), "interest_rate_clean"]
        vals_clipped = vals[(vals >= 1.5) & (vals <= 9.0)]
        counts, edges = np.histogram(vals_clipped, bins=rate_bins)
        rate_hist[str(yr)] = [
            {"bin_start": round(float(edges[i]), 2), "bin_end": round(float(edges[i+1]), 2), "count": int(counts[i]), "pct": round(float(counts[i] / len(vals) * 100), 2)}
            for i in range(len(counts))
        ]

    # 9. Correlation Matrix on Valid Originated Loans
    corr_cols = [
        "loan_amount_usd", "property_value_usd", "income_usd",
        "interest_rate_clean", "rate_spread_clean", "ltv_clean",
        "dti_midpoint", "total_loan_costs_usd", "discount_points_usd",
        "loan_to_income_ratio", "tract_to_msa_income_percentage",
    ]
    corr_df = orig[corr_cols].dropna(thresh=6)
    pearson_corr = corr_df.corr(method="pearson").round(4).to_dict()
    spearman_corr = corr_df.corr(method="spearman").round(4).to_dict()

    # 10. Statistical Tests (Stage 7)
    # Test A: Kruskal-Wallis of interest_rate across 2018-2022 (originated)
    yr_rate_groups = [
        orig.loc[(orig["activity_year"] == yr) & orig["interest_rate_clean"].notna(), "interest_rate_clean"].values
        for yr in range(2018, 2023)
    ]
    kw_stat, kw_p = stats.kruskal(*yr_rate_groups)

    # Test B: Mann-Whitney U of interest_rate 2021 vs 2022
    r21 = orig.loc[(orig["activity_year"] == 2021) & orig["interest_rate_clean"].notna(), "interest_rate_clean"].values
    r22 = orig.loc[(orig["activity_year"] == 2022) & orig["interest_rate_clean"].notna(), "interest_rate_clean"].values
    mw_21_22_u, mw_21_22_p = stats.mannwhitneyu(r21, r22, alternative="two-sided")

    # Test C: Mann-Whitney U of interest_rate Home Purchase vs Refinancing in 2022
    p22 = orig.loc[(orig["activity_year"] == 2022) & (orig["loan_purpose"] == "1") & orig["interest_rate_clean"].notna(), "interest_rate_clean"].values
    ref22 = orig.loc[(orig["activity_year"] == 2022) & (orig["loan_purpose"] == "31") & orig["interest_rate_clean"].notna(), "interest_rate_clean"].values
    mw_pur_ref_u, mw_pur_ref_p = stats.mannwhitneyu(p22, ref22, alternative="two-sided")

    # Test D: Chi-square test of independence between DTI bucket and decision outcome (Originated vs Denied)
    ct_dti = pd.crosstab(dec.loc[dec["dti_bucket"] != "Missing / Exempt", "dti_bucket"], dec.loc[dec["dti_bucket"] != "Missing / Exempt", "is_denied"])
    chi2_dti, chi2_p, chi2_dof, _ = stats.chi2_contingency(ct_dti)

    # Test E: Spearman correlation between discount_points_usd and interest_rate_clean in 2022 Purchase First-Lien Conforming
    sub22 = orig[(orig["activity_year"] == 2022) & (orig["loan_purpose"] == "1") & (orig["loan_type"] == "1") & (orig["lien_status"] == "1")][["discount_points_usd", "interest_rate_clean", "ltv_clean", "loan_amount_usd"]].dropna()
    sp_pts_rate_r, sp_pts_rate_p = stats.spearmanr(sub22["discount_points_usd"], sub22["interest_rate_clean"])

    # Overall Headline Metrics (2018-2022)
    overall = {
        "total_cleaned_records": int(len(df)),
        "total_originated_loans": int(len(orig)),
        "total_originated_volume_usd": round(float(orig["loan_amount_usd"].sum()), 2),
        "total_purchased_loans": int(df["is_purchased"].sum()),
        "total_denied_applications": int(len(denied)),
        "overall_origination_rate_decision_pct": round(float(len(orig) / len(dec) * 100), 2),
        "overall_denial_rate_decision_pct": round(float(len(denied) / len(dec) * 100), 2),
        "overall_median_loan_amount_usd": round(float(orig["loan_amount_usd"].median()), 2),
        "overall_median_interest_rate_pct": round(float(orig["interest_rate_clean"].median()), 4),
        "overall_median_ltv_pct": round(float(orig["ltv_clean"].median()), 2),
        "overall_median_income_usd": round(float(orig["income_usd"].median()), 2),
        "overall_median_total_loan_costs_usd": round(float(orig["total_loan_costs_usd"].median()), 2),
        "utah_counties_covered": int(utah_orig["county_name"].nunique()),
        "distinct_lenders_total": int(df["lei"].nunique()),
    }

    results = {
        "overall": overall,
        "annual_trends": annual_trends,
        "purpose_year": purpose_year,
        "loan_type_year": loan_type_year,
        "conforming_year": conforming_year,
        "county_summary": county_summary,
        "dti_denial": dti_denial,
        "denial_reasons": denial_reasons,
        "lender_concentration": lender_concentration,
        "univariate_originated": univariate,
        "interest_rate_histogram": rate_hist,
        "pearson_correlation": pearson_corr,
        "spearman_correlation": spearman_corr,
        "statistical_tests": {
            "kruskal_wallis_rate_by_year": {"H_stat": round(float(kw_stat), 2), "p_value": float(kw_p)},
            "mann_whitney_rate_2021_vs_2022": {"U_stat": round(float(mw_21_22_u), 2), "p_value": float(mw_21_22_p), "median_2021": round(float(np.median(r21)), 4), "median_2022": round(float(np.median(r22)), 4)},
            "mann_whitney_rate_2022_purchase_vs_refi": {"U_stat": round(float(mw_pur_ref_u), 2), "p_value": float(mw_pur_ref_p), "median_purchase_2022": round(float(np.median(p22)), 4), "median_refi_2022": round(float(np.median(ref22)), 4)},
            "chi2_dti_vs_denial": {"chi2": round(float(chi2_dti), 2), "dof": int(chi2_dof), "p_value": float(chi2_p)},
            "spearman_discount_points_vs_rate_2022_conv_purchase": {"n": int(len(sub22)), "rho": round(float(sp_pts_rate_r), 4), "p_value": float(sp_pts_rate_p)},
        },
    }
    OUT_JSON.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved EDA & analysis results to {OUT_JSON}")


if __name__ == "__main__":
    main()
