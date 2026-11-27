export interface FilterOptions {
  years: number[];
  regions: string[];
  counties: string[];
  purposes: string[];
  loan_types: string[];
  conforming_statuses: string[];
}

export interface KPIs {
  total_records: number;
  originated_count: number;
  originated_volume_usd: number;
  purchased_count: number;
  decision_pool_count: number;
  denied_count: number;
  origination_rate_pct: number;
  denial_rate_pct: number;
  pull_through_rate_pct: number;
  median_loan_amount_usd: number | null;
  median_property_value_usd: number | null;
  median_income_usd: number | null;
  median_interest_rate_pct: number | null;
  median_rate_spread: number | null;
  median_ltv_pct: number | null;
  median_total_loan_costs_usd: number | null;
  median_origination_charges_usd: number | null;
  median_discount_points_usd: number | null;
  discount_points_usage_pct: number;
  distinct_lenders: number;
  top5_lender_share_pct: number;
  top10_lender_share_pct: number;
  hhi_index: number;
}

export interface AnnualTrend {
  year: number;
  total_records: number;
  originated_count: number;
  originated_volume_usd: number;
  denial_rate_pct: number;
  median_interest_rate_pct: number | null;
  p25_interest_rate_pct: number | null;
  p75_interest_rate_pct: number | null;
  median_rate_spread: number | null;
  median_loan_amount_usd: number | null;
  median_property_value_usd: number | null;
  median_income_usd: number | null;
  median_total_loan_costs_usd: number | null;
  median_discount_points_usd: number | null;
  purchase_count: number;
  refi_count: number;
  other_purpose_count: number;
  purchase_share_pct: number;
  refi_share_pct: number;
  jumbo_share_pct: number;
  top5_share_pct: number;
  hhi_index: number;
}

export interface PurposeBreakdown {
  loan_purpose: string;
  originated_count: number;
  share_pct: number;
  originated_volume_usd: number;
  median_loan_amount_usd: number | null;
  median_interest_rate_pct: number | null;
  median_ltv_pct: number | null;
  median_total_loan_costs_usd: number | null;
}

export interface LoanTypeBreakdown {
  loan_type: string;
  decision_pool_count: number;
  originated_count: number;
  share_pct: number;
  denial_rate_pct: number;
  originated_volume_usd: number;
  median_loan_amount_usd: number | null;
  median_interest_rate_pct: number | null;
  median_ltv_pct: number | null;
}

export interface ConformingBreakdown {
  conforming_status: string;
  originated_count: number;
  share_pct: number;
  originated_volume_usd: number;
  median_loan_amount_usd: number | null;
  median_interest_rate_pct: number | null;
  median_ltv_pct: number | null;
}

export interface RateDistBin {
  bin: string;
  lo: number;
  hi: number;
  y2018_pct?: number;
  y2020_pct?: number;
  y2021_pct?: number;
  y2022_pct?: number;
  selected_pct?: number;
  selected_count?: number;
}

export interface DtiRiskRow {
  dti_bucket: string;
  decision_pool_count: number;
  originated_count: number;
  denied_count: number;
  denial_rate_pct: number;
  median_interest_rate_pct: number | null;
}

export interface DenialReasonRow {
  reason: string;
  count: number;
  share_pct: number;
}

export interface CountyRow {
  county_name: string;
  utah_region: string;
  originated_count: number;
  share_pct: number;
  originated_volume_usd: number;
  median_loan_amount_usd: number | null;
  median_property_value_usd: number | null;
  median_income_usd: number | null;
  median_interest_rate_pct: number | null;
  median_ltv_pct: number | null;
  denial_rate_pct: number;
  change_2018_2022_pct: number | null;
}

export interface DashboardPayload {
  filters_applied: {
    year: string;
    region: string;
    county: string;
    purpose: string;
    loan_type: string;
    conforming: string;
  };
  kpis: KPIs;
  annual_trends: AnnualTrend[];
  purpose_breakdown: PurposeBreakdown[];
  loan_type_breakdown: LoanTypeBreakdown[];
  conforming_breakdown: ConformingBreakdown[];
  rate_distribution: RateDistBin[];
  dti_risk: DtiRiskRow[];
  denial_reasons: DenialReasonRow[];
  county_table: CountyRow[];
  statistical_tests: Record<string, unknown>;
}
