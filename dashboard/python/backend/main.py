"""
Backend API service for Utah Mortgage Lending Trends & Rate Dynamics Analysis dashboard.
Serves live-filtered aggregations from the cleaned HMDA Parquet dataset.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

ROOT = Path(__file__).resolve().parents[3]
DATASET_DIR = ROOT / "dataset"
PARQUET_PATH = DATASET_DIR / "utah_hmda_cleaned_transformed_2018_2022.parquet"
EDA_JSON_PATH = DATASET_DIR / "eda_and_analysis_results.json"

NEEDED_COLS = [
    "activity_year", "lei", "county_name", "utah_region", "is_valid_utah_county",
    "loan_purpose_group", "loan_purpose_label", "loan_type_label", "conforming_label",
    "action_taken", "dti_bucket", "denial_reason_1_label",
    "is_originated", "is_purchased", "is_decision_pool", "is_application_pool", "is_denied",
    "loan_amount_usd", "property_value_usd", "income_usd",
    "interest_rate_clean", "rate_spread_clean", "ltv_clean",
    "total_loan_costs_usd", "origination_charges_usd", "discount_points_usd",
]

DTI_ORDER = ["<20%", "20%-<30%", "30%-<36%", "36%-43%", "44%-49%", ">=50%", "Missing / Exempt"]

app = FastAPI(title="Utah HMDA Analytics Service", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DF: pd.DataFrame | None = None
STATIC_RESULTS: dict[str, Any] = {}


def load_data() -> pd.DataFrame:
    global DF, STATIC_RESULTS
    if DF is None:
        DF = pd.read_parquet(PARQUET_PATH, columns=NEEDED_COLS)
        if EDA_JSON_PATH.exists():
            STATIC_RESULTS = json.loads(EDA_JSON_PATH.read_text(encoding="utf-8"))
    return DF


@app.on_event("startup")
def startup_event() -> None:
    load_data()


def _safe_median(s: pd.Series) -> float | None:
    v = s.dropna()
    return round(float(v.median()), 4) if len(v) else None


def _safe_mean(s: pd.Series) -> float | None:
    v = s.dropna()
    return round(float(v.mean()), 4) if len(v) else None


@app.get("/api/health")
def health() -> dict[str, Any]:
    df = load_data()
    return {"status": "ok", "rows_loaded": int(len(df))}


@app.get("/api/filters")
def get_filters() -> dict[str, Any]:
    df = load_data()
    counties = sorted(df.loc[df["is_valid_utah_county"], "county_name"].unique().tolist())
    regions = ["Wasatch Front Core", "High-Growth & Metro Ring", "Rural & Non-Metro"]
    purposes = ["Home Purchase", "Refinance (All)", "Home Improvement & Other"]
    loan_types = ["Conventional", "FHA", "VA", "FSA/RHS"]
    conforming = ["Conforming", "Non-Conforming (Jumbo)"]
    return {
        "years": [2018, 2019, 2020, 2021, 2022],
        "regions": regions,
        "counties": counties,
        "purposes": purposes,
        "loan_types": loan_types,
        "conforming_statuses": conforming,
    }


@lru_cache(maxsize=64)
def compute_dashboard_cached(
    year: str,
    region: str,
    county: str,
    purpose: str,
    loan_type: str,
    conforming: str,
) -> dict[str, Any]:
    df = load_data()
    mask = np.ones(len(df), dtype=bool)
    if year != "All":
        mask &= (df["activity_year"].values == int(year))
    if region != "All":
        mask &= (df["utah_region"].values == region)
    if county != "All":
        mask &= (df["county_name"].values == county)
    if purpose != "All":
        mask &= (df["loan_purpose_group"].values == purpose)
    if loan_type != "All":
        mask &= (df["loan_type_label"].values == loan_type)
    if conforming != "All":
        mask &= (df["conforming_label"].values == conforming)

    sub = df.loc[mask]
    orig = sub[sub["is_originated"]]
    dec = sub[sub["is_decision_pool"]]
    app_pool = sub[sub["is_application_pool"]]
    denied = sub[sub["is_denied"]]
    purchased = sub[sub["is_purchased"]]

    orig_cnt = int(len(orig))
    dec_cnt = int(len(dec))
    app_cnt = int(len(app_pool))
    den_cnt = int(len(denied))

    # Lender concentration on filtered originations
    if orig_cnt > 0:
        l_shares = orig["lei"].value_counts(normalize=True)
        top5_share = round(float(l_shares.head(5).sum() * 100), 2)
        top10_share = round(float(l_shares.head(10).sum() * 100), 2)
        hhi = round(float((l_shares * 100).pow(2).sum()), 2)
        distinct_lenders = int(len(l_shares))
    else:
        top5_share = top10_share = hhi = 0.0
        distinct_lenders = 0

    kpis = {
        "total_records": int(len(sub)),
        "originated_count": orig_cnt,
        "originated_volume_usd": round(float(orig["loan_amount_usd"].sum()), 2) if orig_cnt else 0.0,
        "purchased_count": int(len(purchased)),
        "decision_pool_count": dec_cnt,
        "denied_count": den_cnt,
        "origination_rate_pct": round(orig_cnt / dec_cnt * 100, 2) if dec_cnt else 0.0,
        "denial_rate_pct": round(den_cnt / dec_cnt * 100, 2) if dec_cnt else 0.0,
        "pull_through_rate_pct": round(orig_cnt / app_cnt * 100, 2) if app_cnt else 0.0,
        "median_loan_amount_usd": _safe_median(orig["loan_amount_usd"]),
        "median_property_value_usd": _safe_median(orig["property_value_usd"]),
        "median_income_usd": _safe_median(orig["income_usd"]),
        "median_interest_rate_pct": _safe_median(orig["interest_rate_clean"]),
        "median_rate_spread": _safe_median(orig["rate_spread_clean"]),
        "median_ltv_pct": _safe_median(orig["ltv_clean"]),
        "median_total_loan_costs_usd": _safe_median(orig["total_loan_costs_usd"]),
        "median_origination_charges_usd": _safe_median(orig["origination_charges_usd"]),
        "median_discount_points_usd": _safe_median(orig["discount_points_usd"]),
        "discount_points_usage_pct": round(float(orig["discount_points_usd"].notna().mean() * 100), 2) if orig_cnt else 0.0,
        "distinct_lenders": distinct_lenders,
        "top5_lender_share_pct": top5_share,
        "top10_lender_share_pct": top10_share,
        "hhi_index": hhi,
    }

    # Annual trends (across years present in filtered slice)
    annual_trends = []
    for yr, grp in sub.groupby("activity_year"):
        g_o = grp[grp["is_originated"]]
        g_d = grp[grp["is_decision_pool"]]
        g_den = grp[grp["is_denied"]]
        o_n = int(len(g_o))
        d_n = int(len(g_d))
        if o_n > 0:
            ls = g_o["lei"].value_counts(normalize=True)
            yr_hhi = round(float((ls * 100).pow(2).sum()), 2)
            yr_top5 = round(float(ls.head(5).sum() * 100), 2)
        else:
            yr_hhi = yr_top5 = 0.0
        annual_trends.append({
            "year": int(yr),
            "total_records": int(len(grp)),
            "originated_count": o_n,
            "originated_volume_usd": round(float(g_o["loan_amount_usd"].sum()), 2) if o_n else 0.0,
            "denial_rate_pct": round(len(g_den) / d_n * 100, 2) if d_n else 0.0,
            "median_interest_rate_pct": _safe_median(g_o["interest_rate_clean"]),
            "p25_interest_rate_pct": round(float(g_o["interest_rate_clean"].quantile(0.25)), 4) if g_o["interest_rate_clean"].notna().any() else None,
            "p75_interest_rate_pct": round(float(g_o["interest_rate_clean"].quantile(0.75)), 4) if g_o["interest_rate_clean"].notna().any() else None,
            "median_rate_spread": _safe_median(g_o["rate_spread_clean"]),
            "median_loan_amount_usd": _safe_median(g_o["loan_amount_usd"]),
            "median_property_value_usd": _safe_median(g_o["property_value_usd"]),
            "median_income_usd": _safe_median(g_o["income_usd"]),
            "median_total_loan_costs_usd": _safe_median(g_o["total_loan_costs_usd"]),
            "median_discount_points_usd": _safe_median(g_o["discount_points_usd"]),
            "purchase_count": int((g_o["loan_purpose_group"] == "Home Purchase").sum()),
            "refi_count": int((g_o["loan_purpose_group"] == "Refinance (All)").sum()),
            "other_purpose_count": int((g_o["loan_purpose_group"] == "Home Improvement & Other").sum()),
            "purchase_share_pct": round(float((g_o["loan_purpose_group"] == "Home Purchase").mean() * 100), 2) if o_n else 0.0,
            "refi_share_pct": round(float((g_o["loan_purpose_group"] == "Refinance (All)").mean() * 100), 2) if o_n else 0.0,
            "jumbo_share_pct": round(float((g_o["conforming_label"] == "Non-Conforming (Jumbo)").mean() * 100), 2) if o_n else 0.0,
            "top5_share_pct": yr_top5,
            "hhi_index": yr_hhi,
        })

    # Purpose breakdown
    purpose_breakdown = []
    for purp, grp in orig.groupby("loan_purpose_label"):
        purpose_breakdown.append({
            "loan_purpose": purp,
            "originated_count": int(len(grp)),
            "share_pct": round(len(grp) / orig_cnt * 100, 2) if orig_cnt else 0.0,
            "originated_volume_usd": round(float(grp["loan_amount_usd"].sum()), 2),
            "median_loan_amount_usd": _safe_median(grp["loan_amount_usd"]),
            "median_interest_rate_pct": _safe_median(grp["interest_rate_clean"]),
            "median_ltv_pct": _safe_median(grp["ltv_clean"]),
            "median_total_loan_costs_usd": _safe_median(grp["total_loan_costs_usd"]),
        })
    purpose_breakdown.sort(key=lambda x: x["originated_count"], reverse=True)

    # Loan type breakdown (decision pool for denial + originated for rates)
    loan_type_breakdown = []
    for lt, grp in dec.groupby("loan_type_label"):
        g_o = grp[grp["is_originated"]]
        g_den = grp[grp["is_denied"]]
        loan_type_breakdown.append({
            "loan_type": lt,
            "decision_pool_count": int(len(grp)),
            "originated_count": int(len(g_o)),
            "share_pct": round(len(g_o) / orig_cnt * 100, 2) if orig_cnt else 0.0,
            "denial_rate_pct": round(len(g_den) / len(grp) * 100, 2) if len(grp) else 0.0,
            "originated_volume_usd": round(float(g_o["loan_amount_usd"].sum()), 2) if len(g_o) else 0.0,
            "median_loan_amount_usd": _safe_median(g_o["loan_amount_usd"]),
            "median_interest_rate_pct": _safe_median(g_o["interest_rate_clean"]),
            "median_ltv_pct": _safe_median(g_o["ltv_clean"]),
        })
    loan_type_breakdown.sort(key=lambda x: x["originated_count"], reverse=True)

    # Conforming vs Jumbo breakdown
    conforming_breakdown = []
    for conf, grp in orig[orig["conforming_label"].isin(["Conforming", "Non-Conforming (Jumbo)"])].groupby("conforming_label"):
        conforming_breakdown.append({
            "conforming_status": conf,
            "originated_count": int(len(grp)),
            "share_pct": round(len(grp) / orig_cnt * 100, 2) if orig_cnt else 0.0,
            "originated_volume_usd": round(float(grp["loan_amount_usd"].sum()), 2),
            "median_loan_amount_usd": _safe_median(grp["loan_amount_usd"]),
            "median_interest_rate_pct": _safe_median(grp["interest_rate_clean"]),
            "median_ltv_pct": _safe_median(grp["ltv_clean"]),
        })

    # Interest rate distribution (0.5% bins from 1.5% to 9.0%) comparing 2020, 2021, 2022 (or selected year)
    edges = np.arange(1.5, 9.5, 0.5)
    rate_dist = []
    for i in range(len(edges) - 1):
        lo, hi = float(edges[i]), float(edges[i + 1])
        label = f"{lo:.1f}-{hi:.1f}%"
        row: dict[str, Any] = {"bin": label, "lo": lo, "hi": hi}
        if year == "All":
            for y_check in [2018, 2020, 2021, 2022]:
                vals = orig.loc[(orig["activity_year"] == y_check) & orig["interest_rate_clean"].notna(), "interest_rate_clean"]
                cnt = int(((vals >= lo) & (vals < hi)).sum())
                row[f"y{y_check}_pct"] = round(cnt / len(vals) * 100, 2) if len(vals) else 0.0
        else:
            vals = orig.loc[orig["interest_rate_clean"].notna(), "interest_rate_clean"]
            cnt = int(((vals >= lo) & (vals < hi)).sum())
            row["selected_pct"] = round(cnt / len(vals) * 100, 2) if len(vals) else 0.0
            row["selected_count"] = cnt
        rate_dist.append(row)

    # DTI risk breakdown
    dti_risk = []
    for bkt in DTI_ORDER:
        grp = dec[dec["dti_bucket"] == bkt]
        if len(grp) == 0:
            continue
        g_o = grp[grp["is_originated"]]
        g_den = grp[grp["is_denied"]]
        dti_risk.append({
            "dti_bucket": bkt,
            "decision_pool_count": int(len(grp)),
            "originated_count": int(len(g_o)),
            "denied_count": int(len(g_den)),
            "denial_rate_pct": round(len(g_den) / len(grp) * 100, 2),
            "median_interest_rate_pct": _safe_median(g_o["interest_rate_clean"]),
        })

    # Denial reasons
    denial_reasons = []
    for reason, grp in denied.groupby("denial_reason_1_label"):
        denial_reasons.append({
            "reason": reason,
            "count": int(len(grp)),
            "share_pct": round(len(grp) / den_cnt * 100, 2) if den_cnt else 0.0,
        })
    denial_reasons.sort(key=lambda x: x["count"], reverse=True)

    # County table (valid Utah counties)
    utah_orig = orig[orig["is_valid_utah_county"]]
    utah_dec = dec[dec["is_valid_utah_county"]]
    county_table = []
    if len(utah_orig):
        dec_counts = utah_dec.groupby("county_name")["is_denied"].agg(["count", "sum"]).to_dict("index")
        yr_counts = utah_orig.groupby(["county_name", "activity_year"]).size().to_dict()
        for cname, grp in utah_orig.groupby("county_name"):
            dc = dec_counts.get(cname, {"count": 0, "sum": 0})
            c18 = int(yr_counts.get((cname, 2018), 0))
            c22 = int(yr_counts.get((cname, 2022), 0))
            county_table.append({
                "county_name": cname,
                "utah_region": grp["utah_region"].iloc[0],
                "originated_count": int(len(grp)),
                "share_pct": round(len(grp) / len(utah_orig) * 100, 2),
                "originated_volume_usd": round(float(grp["loan_amount_usd"].sum()), 2),
                "median_loan_amount_usd": _safe_median(grp["loan_amount_usd"]),
                "median_property_value_usd": _safe_median(grp["property_value_usd"]),
                "median_income_usd": _safe_median(grp["income_usd"]),
                "median_interest_rate_pct": _safe_median(grp["interest_rate_clean"]),
                "median_ltv_pct": _safe_median(grp["ltv_clean"]),
                "denial_rate_pct": round(float(dc["sum"] / dc["count"] * 100), 2) if dc["count"] else 0.0,
                "change_2018_2022_pct": round((c22 - c18) / c18 * 100, 2) if c18 else None,
            })
        county_table.sort(key=lambda x: x["originated_count"], reverse=True)

    return {
        "filters_applied": {
            "year": year,
            "region": region,
            "county": county,
            "purpose": purpose,
            "loan_type": loan_type,
            "conforming": conforming,
        },
        "kpis": kpis,
        "annual_trends": annual_trends,
        "purpose_breakdown": purpose_breakdown,
        "loan_type_breakdown": loan_type_breakdown,
        "conforming_breakdown": conforming_breakdown,
        "rate_distribution": rate_dist,
        "dti_risk": dti_risk,
        "denial_reasons": denial_reasons[:8],
        "county_table": county_table,
        "statistical_tests": STATIC_RESULTS.get("statistical_tests", {}),
    }


@app.get("/api/dashboard")
def get_dashboard(
    year: str = Query("All"),
    region: str = Query("All"),
    county: str = Query("All"),
    purpose: str = Query("All"),
    loan_type: str = Query("All"),
    conforming: str = Query("All"),
) -> dict[str, Any]:
    return compute_dashboard_cached(year, region, county, purpose, loan_type, conforming)
