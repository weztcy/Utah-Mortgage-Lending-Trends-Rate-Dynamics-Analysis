"use client";

import React, { useEffect, useMemo, useState } from "react";
import {
  Area,
  AreaChart,
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  ComposedChart,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import {
  Activity,
  AlertTriangle,
  ArrowDownRight,
  ArrowUpRight,
  BarChart3,
  Building2,
  Compass,
  DollarSign,
  Filter,
  Info,
  Layers,
  MapPin,
  Percent,
  RotateCcw,
  Search,
  ShieldAlert,
  TrendingUp,
} from "lucide-react";
import type { DashboardPayload, FilterOptions } from "@/lib/types";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE ?? "http://127.0.0.1:8000";

const fmtInt = (n: number | null | undefined) =>
  n == null ? "—" : new Intl.NumberFormat("id-ID").format(Math.round(n));

const fmtUsd = (n: number | null | undefined) =>
  n == null ? "—" : "$" + new Intl.NumberFormat("en-US").format(Math.round(n));

const fmtUsdCompact = (n: number | null | undefined) => {
  if (n == null) return "—";
  if (n >= 1e9) return `$${(n / 1e9).toFixed(2)}B`;
  if (n >= 1e6) return `$${(n / 1e6).toFixed(1)}M`;
  if (n >= 1e3) return `$${(n / 1e3).toFixed(0)}K`;
  return `$${n.toFixed(0)}`;
};

const fmtPct = (n: number | null | undefined, digits = 2) =>
  n == null ? "—" : `${n.toFixed(digits)}%`;

const NAV_ITEMS = [
  { id: "ringkasan", label: "Ringkasan Eksekutif", icon: Activity },
  { id: "tren-bunga", label: "Tren & Suku Bunga", icon: TrendingUp },
  { id: "produk-biaya", label: "Produk & Biaya", icon: Layers },
  { id: "risiko-dti", label: "Risiko DTI & Penolakan", icon: ShieldAlert },
  { id: "geografi", label: "Geografi County", icon: MapPin },
  { id: "insights", label: "Insights & Rekomendasi", icon: Compass },
];

const TOOLTIP_STYLE = {
  backgroundColor: "#0B1220",
  border: "1px solid rgba(148, 163, 184, 0.22)",
  borderRadius: "8px",
  color: "#F1F5F9",
  fontSize: "12px",
};

export default function DashboardView() {
  const [filterOpts, setFilterOpts] = useState<FilterOptions | null>(null);
  const [data, setData] = useState<DashboardPayload | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  const [year, setYear] = useState<string>("All");
  const [region, setRegion] = useState<string>("All");
  const [county, setCounty] = useState<string>("All");
  const [purpose, setPurpose] = useState<string>("All");
  const [loanType, setLoanType] = useState<string>("All");
  const [conforming, setConforming] = useState<string>("All");
  const [countySearch, setCountySearch] = useState<string>("");
  const [activeNav, setActiveNav] = useState<string>("ringkasan");

  useEffect(() => {
    fetch(`${API_BASE}/api/filters`)
      .then((r) => {
        if (!r.ok) throw new Error("Gagal memuat opsi filter");
        return r.json();
      })
      .then((res: FilterOptions) => setFilterOpts(res))
      .catch(() => {
        /* ditangani oleh fetch utama */
      });
  }, []);

  useEffect(() => {
    setLoading(true);
    setError(null);
    const params = new URLSearchParams({
      year,
      region,
      county,
      purpose,
      loan_type: loanType,
      conforming,
    });
    fetch(`${API_BASE}/api/dashboard?${params.toString()}`)
      .then((r) => {
        if (!r.ok) throw new Error(`Status ${r.status}`);
        return r.json();
      })
      .then((res: DashboardPayload) => {
        setData(res);
        setLoading(false);
      })
      .catch((err) => {
        setError(err instanceof Error ? err.message : "Gagal memuat data analisis");
        setLoading(false);
      });
  }, [year, region, county, purpose, loanType, conforming]);

  const resetFilters = () => {
    setYear("All");
    setRegion("All");
    setCounty("All");
    setPurpose("All");
    setLoanType("All");
    setConforming("All");
    setCountySearch("");
  };

  const filteredCounties = useMemo(() => {
    if (!data) return [];
    const q = countySearch.trim().toLowerCase();
    if (!q) return data.county_table;
    return data.county_table.filter(
      (c) =>
        c.county_name.toLowerCase().includes(q) ||
        c.utah_region.toLowerCase().includes(q)
    );
  }, [data, countySearch]);

  const scrollToSection = (id: string) => {
    setActiveNav(id);
    const el = document.getElementById(id);
    if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
  };

  if (error) {
    return (
      <div className="min-h-screen bg-[#070B14] flex items-center justify-center p-6">
        <div className="max-w-md w-full bg-[#0F1624] border border-rose-500/30 rounded-xl p-6 text-center">
          <AlertTriangle className="w-10 h-10 text-rose-400 mx-auto mb-3" />
          <h2 className="text-lg font-semibold text-slate-100 mb-1">
            Layanan Data Tidak Tersedia
          </h2>
          <p className="text-sm text-slate-400 mb-4">
            Tidak dapat memuat metrik dashboard ({error}). Pastikan layanan data aktif dan coba kembali.
          </p>
          <button
            onClick={resetFilters}
            className="px-4 py-2 rounded-lg bg-sky-500/20 text-sky-300 border border-sky-500/30 text-sm hover:bg-sky-500/30"
          >
            Muat Ulang
          </button>
        </div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="min-h-screen bg-[#070B14] flex items-center justify-center">
        <div className="text-center space-y-3">
          <div className="w-10 h-10 border-2 border-sky-400 border-t-transparent rounded-full animate-spin mx-auto" />
          <p className="text-sm text-slate-400">Memuat ringkasan data pasar hipotek Utah...</p>
        </div>
      </div>
    );
  }

  const k = data.kpis;
  const trends = data.annual_trends;
  const activeFilterCount = [year, region, county, purpose, loanType, conforming].filter(
    (v) => v !== "All"
  ).length;

  return (
    <div data-dashboard-ready="true" className="min-h-screen bg-[#070B14] text-slate-100 flex">
      {/* Left Sidebar Navigation & Global Filters */}
      <aside className="w-72 shrink-0 bg-[#0B111E] border-r border-slate-800/80">
        <div className="sticky top-0 h-screen overflow-y-auto p-5 flex flex-col gap-6">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="h-2.5 w-2.5 rounded-full bg-sky-400 shadow-[0_0_10px_#38BDF8]" />
            <span className="text-xs font-semibold uppercase tracking-wider text-sky-400">
              Utah Housing Market
            </span>
          </div>
          <h2 className="text-sm font-bold text-white leading-snug">
            Utah Mortgage Lending Trends &amp; Rate Dynamics Analysis
          </h2>
          <p className="text-[11px] text-slate-400 mt-1">
            Periode Pelaporan: 2018–2022 · 29 County
          </p>
        </div>

        {/* Navigation Links */}
        <nav className="space-y-1">
          <div className="text-[10px] font-semibold uppercase tracking-wider text-slate-500 px-2 mb-1.5">
            Navigasi Analisis
          </div>
          {NAV_ITEMS.map((item) => {
            const Icon = item.icon;
            const isActive = activeNav === item.id;
            return (
              <button
                key={item.id}
                onClick={() => scrollToSection(item.id)}
                className={`w-full flex items-center gap-2.5 px-3 py-2 rounded-lg text-xs font-medium transition-colors text-left ${
                  isActive
                    ? "bg-sky-500/15 text-sky-300 border border-sky-500/30"
                    : "text-slate-400 hover:text-slate-200 hover:bg-slate-800/50 border border-transparent"
                }`}
              >
                <Icon className="w-3.5 h-3.5 shrink-0" />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>

        {/* Global Filters */}
        <div className="space-y-3 border-t border-slate-800/80 pt-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-1.5 text-[11px] font-semibold uppercase tracking-wider text-slate-400">
              <Filter className="w-3.5 h-3.5 text-sky-400" />
              <span>Filter Global</span>
            </div>
            {activeFilterCount > 0 && (
              <button
                onClick={resetFilters}
                className="flex items-center gap-1 text-[11px] text-sky-400 hover:text-sky-300"
              >
                <RotateCcw className="w-3 h-3" />
                Reset ({activeFilterCount})
              </button>
            )}
          </div>

          <div className="space-y-2.5 text-xs">
            <label className="block">
              <span className="text-[11px] text-slate-400 block mb-1">Tahun Aktivitas</span>
              <select
                value={year}
                onChange={(e) => setYear(e.target.value)}
                className="w-full bg-[#11192B] border border-slate-700/80 rounded-lg px-2.5 py-1.5 text-slate-100 focus:outline-none focus:border-sky-500"
              >
                <option value="All">Semua Tahun (2018–2022)</option>
                {filterOpts?.years.map((y) => (
                  <option key={y} value={String(y)}>
                    {y}
                  </option>
                ))}
              </select>
            </label>

            <label className="block">
              <span className="text-[11px] text-slate-400 block mb-1">Wilayah Utah</span>
              <select
                value={region}
                onChange={(e) => {
                  setRegion(e.target.value);
                  setCounty("All");
                }}
                className="w-full bg-[#11192B] border border-slate-700/80 rounded-lg px-2.5 py-1.5 text-slate-100 focus:outline-none focus:border-sky-500"
              >
                <option value="All">Semua Wilayah</option>
                {filterOpts?.regions.map((r) => (
                  <option key={r} value={r}>
                    {r}
                  </option>
                ))}
              </select>
            </label>

            <label className="block">
              <span className="text-[11px] text-slate-400 block mb-1">County</span>
              <select
                value={county}
                onChange={(e) => setCounty(e.target.value)}
                className="w-full bg-[#11192B] border border-slate-700/80 rounded-lg px-2.5 py-1.5 text-slate-100 focus:outline-none focus:border-sky-500"
              >
                <option value="All">Semua 29 County</option>
                {filterOpts?.counties.map((c) => (
                  <option key={c} value={c}>
                    {c}
                  </option>
                ))}
              </select>
            </label>

            <label className="block">
              <span className="text-[11px] text-slate-400 block mb-1">Tujuan Pinjaman</span>
              <select
                value={purpose}
                onChange={(e) => setPurpose(e.target.value)}
                className="w-full bg-[#11192B] border border-slate-700/80 rounded-lg px-2.5 py-1.5 text-slate-100 focus:outline-none focus:border-sky-500"
              >
                <option value="All">Semua Tujuan</option>
                {filterOpts?.purposes.map((p) => (
                  <option key={p} value={p}>
                    {p}
                  </option>
                ))}
              </select>
            </label>

            <label className="block">
              <span className="text-[11px] text-slate-400 block mb-1">Jenis Pinjaman</span>
              <select
                value={loanType}
                onChange={(e) => setLoanType(e.target.value)}
                className="w-full bg-[#11192B] border border-slate-700/80 rounded-lg px-2.5 py-1.5 text-slate-100 focus:outline-none focus:border-sky-500"
              >
                <option value="All">Semua Jenis</option>
                {filterOpts?.loan_types.map((lt) => (
                  <option key={lt} value={lt}>
                    {lt}
                  </option>
                ))}
              </select>
            </label>

            <label className="block">
              <span className="text-[11px] text-slate-400 block mb-1">Status Conforming</span>
              <select
                value={conforming}
                onChange={(e) => setConforming(e.target.value)}
                className="w-full bg-[#11192B] border border-slate-700/80 rounded-lg px-2.5 py-1.5 text-slate-100 focus:outline-none focus:border-sky-500"
              >
                <option value="All">Semua Status</option>
                {filterOpts?.conforming_statuses.map((cs) => (
                  <option key={cs} value={cs}>
                    {cs}
                  </option>
                ))}
              </select>
            </label>
          </div>
        </div>

        <div className="mt-auto bg-[#101829] border border-slate-800/90 rounded-lg p-3 text-[11px] text-slate-400 space-y-1">
          <div className="text-slate-200 font-medium">Cakupan Data Aktif</div>
          <div>Total Catatan: <span className="text-slate-100 tabular-nums">{fmtInt(k.total_records)}</span></div>
          <div>Originated Loans: <span className="text-sky-300 tabular-nums">{fmtInt(k.originated_count)}</span></div>
          <div>Purchased Loans: <span className="text-slate-300 tabular-nums">{fmtInt(k.purchased_count)}</span></div>
          {loading && <div className="text-amber-300 pt-1">Memperbarui metrik...</div>}
        </div>
        </div>
      </aside>

      {/* Main Analytical Workspace */}
      <main className="flex-1 min-w-0 p-6 lg:p-8 space-y-7">
        {/* Dashboard Header */}
        <header id="ringkasan" className="bg-[#0F1624] border border-slate-800/90 rounded-2xl p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <div className="flex flex-wrap items-center gap-2.5 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-medium bg-sky-500/15 text-sky-300 border border-sky-500/25">
                  Executive Summary
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-xs font-medium bg-slate-800 text-slate-300 border border-slate-700">
                  Periode: {year === "All" ? "2018–2022" : year}
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-xs font-medium bg-emerald-500/10 text-emerald-300 border border-emerald-500/20">
                  Data Terverifikasi: {fmtInt(k.total_records)} Baris
                </span>
              </div>
              <h1 className="text-2xl lg:text-3xl font-bold tracking-tight text-white">
                Utah Mortgage Lending Trends &amp; Rate Dynamics Analysis
              </h1>
              <p className="text-sm text-slate-400 mt-1.5 max-w-4xl">
                Analisis komprehensif siklus boom kredit hipotek (2018–2021) dan fase pengetatan suku bunga (2022) di Negara Bagian Utah, mencakup volume kredit, pergeseran bauran produk, biaya penutupan, risiko DTI, serta dinamika 29 county. Sumber: Utah HMDA Loan/Application Register (2018–2022).
              </p>
            </div>
            <div className="text-right text-xs text-slate-400 space-y-1">
              <div>Pembaruan Terakhir: <span className="text-slate-200 font-medium">27 November 2026</span></div>
              <div>Lender Originating Unik: <span className="text-sky-300 font-semibold tabular-nums">{fmtInt(k.distinct_lenders)}</span></div>
              <div>Top-5 Market Share: <span className="text-amber-300 font-semibold tabular-nums">{fmtPct(k.top5_lender_share_pct)}</span></div>
            </div>
          </div>
        </header>

        {/* Primary KPI Cards */}
        <section className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
          <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
            <div className="flex items-center justify-between text-xs text-slate-400 mb-2">
              <span>Total Originated Loans</span>
              <BarChart3 className="w-4 h-4 text-sky-400" />
            </div>
            <div className="text-3xl font-bold text-white tabular-nums">{fmtInt(k.originated_count)}</div>
            <div className="mt-2 flex items-center gap-3 text-xs">
              <span className="text-emerald-400 font-medium">Origination Rate: {fmtPct(k.origination_rate_pct)}</span>
              <span className="text-slate-500">|</span>
              <span className="text-slate-400">Pull-Through: {fmtPct(k.pull_through_rate_pct)}</span>
            </div>
          </div>

          <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
            <div className="flex items-center justify-between text-xs text-slate-400 mb-2">
              <span>Total Originated Volume (USD)</span>
              <DollarSign className="w-4 h-4 text-emerald-400" />
            </div>
            <div className="text-3xl font-bold text-white tabular-nums">{fmtUsdCompact(k.originated_volume_usd)}</div>
            <div className="mt-2 text-xs text-slate-400 tabular-nums">
              Median Loan Amount: <span className="text-slate-200 font-medium">{fmtUsd(k.median_loan_amount_usd)}</span> · Properti: <span className="text-slate-200 font-medium">{fmtUsd(k.median_property_value_usd)}</span>
            </div>
          </div>

          <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
            <div className="flex items-center justify-between text-xs text-slate-400 mb-2">
              <span>Median Interest Rate &amp; Spread</span>
              <Percent className="w-4 h-4 text-amber-400" />
            </div>
            <div className="text-3xl font-bold text-amber-300 tabular-nums">{fmtPct(k.median_interest_rate_pct, 3)}</div>
            <div className="mt-2 text-xs text-slate-400 tabular-nums">
              Median Rate Spread: <span className="text-slate-200 font-medium">{k.median_rate_spread != null ? `${k.median_rate_spread.toFixed(3)} pp` : "—"}</span> · Median LTV: <span className="text-slate-200 font-medium">{fmtPct(k.median_ltv_pct, 1)}</span>
            </div>
          </div>

          <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
            <div className="flex items-center justify-between text-xs text-slate-400 mb-2">
              <span>Decision-Pool Denial Rate</span>
              <ShieldAlert className="w-4 h-4 text-rose-400" />
            </div>
            <div className="text-3xl font-bold text-rose-300 tabular-nums">{fmtPct(k.denial_rate_pct)}</div>
            <div className="mt-2 text-xs text-slate-400 tabular-nums">
              <span className="text-rose-300 font-medium">{fmtInt(k.denied_count)}</span> aplikasi ditolak dari <span className="text-slate-200">{fmtInt(k.decision_pool_count)}</span> keputusan
            </div>
          </div>

          <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
            <div className="flex items-center justify-between text-xs text-slate-400 mb-2">
              <span>Median Total Loan Costs</span>
              <Activity className="w-4 h-4 text-indigo-400" />
            </div>
            <div className="text-3xl font-bold text-white tabular-nums">{fmtUsd(k.median_total_loan_costs_usd)}</div>
            <div className="mt-2 text-xs text-slate-400 tabular-nums">
              Origination Charges: <span className="text-slate-200">{fmtUsd(k.median_origination_charges_usd)}</span> · Points: <span className="text-amber-300">{fmtUsd(k.median_discount_points_usd)}</span> ({fmtPct(k.discount_points_usage_pct, 1)})
            </div>
          </div>

          <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
            <div className="flex items-center justify-between text-xs text-slate-400 mb-2">
              <span>Pendapatan Pemohon &amp; Struktur Pasar</span>
              <Building2 className="w-4 h-4 text-cyan-400" />
            </div>
            <div className="text-3xl font-bold text-white tabular-nums">{fmtUsd(k.median_income_usd)}</div>
            <div className="mt-2 text-xs text-slate-400 tabular-nums">
              Top-10 Lender Share: <span className="text-sky-300 font-medium">{fmtPct(k.top10_lender_share_pct)}</span> · HHI: <span className="text-slate-200 font-medium">{k.hhi_index.toFixed(1)}</span>
            </div>
          </div>
        </section>

        {/* Section 2: Volume Trends & Interest Rate Dynamics */}
        <section id="tren-bunga" className="space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-lg font-semibold text-white">Tren Volume Kredit &amp; Dinamika Suku Bunga</h2>
              <p className="text-xs text-slate-400">Evolusi realisasi kredit, lonjakan nilai nominal properti, dan pergeseran sebaran suku bunga 2018–2022</p>
            </div>
          </div>

          <div className="grid grid-cols-1 xl:grid-cols-2 gap-5">
            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <div className="flex items-center justify-between mb-3">
                <div>
                  <h3 className="text-sm font-semibold text-slate-100">Tren Tahunan Originated Loans &amp; Total Volume (USD)</h3>
                  <p className="text-xs text-slate-400">Lonjakan 2020–2021 diikuti kontraksi volume -46,3% pada 2022</p>
                </div>
              </div>
              <div className="h-72 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <ComposedChart data={trends} margin={{ top: 10, right: 14, left: 0, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis dataKey="year" stroke="#94A3B8" tick={{ fontSize: 12 }} />
                    <YAxis yAxisId="left" stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`} />
                    <YAxis yAxisId="right" orientation="right" stroke="#10B981" tick={{ fontSize: 11 }} tickFormatter={(v) => `$${(v / 1e9).toFixed(0)}B`} />
                    <Tooltip
                      contentStyle={TOOLTIP_STYLE}
                      formatter={(val: number, name: string) =>
                        name.includes("Volume") ? [fmtUsdCompact(val), name] : [fmtInt(val), name]
                      }
                    />
                    <Legend wrapperStyle={{ fontSize: "12px" }} />
                    <Bar yAxisId="left" dataKey="originated_count" name="Originated Loans" fill="#38BDF8" radius={[5, 5, 0, 0]} isAnimationActive={false} />
                    <Line yAxisId="right" type="monotone" dataKey="originated_volume_usd" name="Volume Kredit (USD)" stroke="#10B981" strokeWidth={2.8} dot={{ r: 4 }} isAnimationActive={false} />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <div className="flex items-center justify-between mb-3">
                <div>
                  <h3 className="text-sm font-semibold text-slate-100">
                    {year === "All"
                      ? "Pergeseran Distribusi Suku Bunga (2018, 2020, 2021 vs 2022)"
                      : `Distribusi Suku Bunga Tahun ${year} (% Pinjaman)`}
                  </h3>
                  <p className="text-xs text-slate-400">Kompresi ke rentang 2,75–3,00% di 2020–2021 dan pelebaran tajam ke 4,50–7,50% di 2022</p>
                </div>
              </div>
              <div className="h-72 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart key={`rate-dist-${year}`} data={data.rate_distribution} margin={{ top: 10, right: 14, left: -10, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis dataKey="bin" stroke="#94A3B8" tick={{ fontSize: 10 }} interval={1} />
                    <YAxis stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `${v}%`} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} formatter={(val: number) => `${val.toFixed(2)}%`} />
                    <Legend wrapperStyle={{ fontSize: "12px" }} />
                    {year === "All" && (
                      <Area type="monotone" dataKey="y2018_pct" name="2018 (%)" stroke="#818CF8" fill="#818CF8" fillOpacity={0.08} strokeWidth={1.8} isAnimationActive={false} />
                    )}
                    {year === "All" && (
                      <Area type="monotone" dataKey="y2020_pct" name="2020 (%)" stroke="#38BDF8" fill="#38BDF8" fillOpacity={0.14} strokeWidth={2} isAnimationActive={false} />
                    )}
                    {year === "All" && (
                      <Area type="monotone" dataKey="y2021_pct" name="2021 (%)" stroke="#10B981" fill="#10B981" fillOpacity={0.15} strokeWidth={2.2} isAnimationActive={false} />
                    )}
                    {year === "All" && (
                      <Area type="monotone" dataKey="y2022_pct" name="2022 (%)" stroke="#F59E0B" fill="#F59E0B" fillOpacity={0.2} strokeWidth={2.4} isAnimationActive={false} />
                    )}
                    {year !== "All" && (
                      <Area type="monotone" dataKey="selected_pct" name={`Tahun ${year} (%)`} stroke="#38BDF8" fill="#38BDF8" fillOpacity={0.22} strokeWidth={2.4} isAnimationActive={false} />
                    )}
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>

          {/* Trend Row 2: Median Rate & Spread + Property Value vs Loan Amount */}
          <div className="grid grid-cols-1 xl:grid-cols-2 gap-5">
            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <h3 className="text-sm font-semibold text-slate-100">Rentang Suku Bunga (P25, Median, P75) &amp; Rate Spread</h3>
              <p className="text-xs text-slate-400 mb-3">Dispersi antar-kuartil suku bunga melebar dari 53,7 bps (2021) menjadi 200 bps (2022)</p>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={trends} margin={{ top: 10, right: 14, left: -10, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis dataKey="year" stroke="#94A3B8" tick={{ fontSize: 12 }} />
                    <YAxis stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `${v}%`} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} />
                    <Legend wrapperStyle={{ fontSize: "12px" }} />
                    <Line type="monotone" dataKey="p75_interest_rate_pct" name="P75 Bunga (%)" stroke="#F43F5E" strokeDasharray="4 4" strokeWidth={1.8} isAnimationActive={false} />
                    <Line type="monotone" dataKey="median_interest_rate_pct" name="Median Bunga (%)" stroke="#F59E0B" strokeWidth={2.8} dot={{ r: 4 }} isAnimationActive={false} />
                    <Line type="monotone" dataKey="p25_interest_rate_pct" name="P25 Bunga (%)" stroke="#38BDF8" strokeDasharray="4 4" strokeWidth={1.8} isAnimationActive={false} />
                    <Line type="monotone" dataKey="median_rate_spread" name="Median Rate Spread (pp)" stroke="#10B981" strokeWidth={2} isAnimationActive={false} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <h3 className="text-sm font-semibold text-slate-100">Kesenjangan Nilai Properti vs Plafon Pinjaman &amp; Pendapatan (Median USD)</h3>
              <p className="text-xs text-slate-400 mb-3">Nilai properti (+72,1%) tumbuh jauh lebih cepat daripada pendapatan pemohon (+32,9%)</p>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={trends} margin={{ top: 10, right: 14, left: 6, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis dataKey="year" stroke="#94A3B8" tick={{ fontSize: 12 }} />
                    <YAxis stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `$${(v / 1000).toFixed(0)}k`} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} formatter={(val: number) => fmtUsd(val)} />
                    <Legend wrapperStyle={{ fontSize: "12px" }} />
                    <Line type="monotone" dataKey="median_property_value_usd" name="Median Nilai Properti" stroke="#818CF8" strokeWidth={2.6} dot={{ r: 4 }} isAnimationActive={false} />
                    <Line type="monotone" dataKey="median_loan_amount_usd" name="Median Loan Amount" stroke="#38BDF8" strokeWidth={2.6} dot={{ r: 4 }} isAnimationActive={false} />
                    <Line type="monotone" dataKey="median_income_usd" name="Median Pendapatan Tahunan" stroke="#10B981" strokeWidth={2.4} dot={{ r: 4 }} isAnimationActive={false} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        </section>

        {/* Section 3: Product Mix, Conforming vs Jumbo & Loan Costs */}
        <section id="produk-biaya" className="space-y-4">
          <div>
            <h2 className="text-lg font-semibold text-white">Komposisi Produk, Conforming vs Jumbo &amp; Biaya Penutupan</h2>
            <p className="text-xs text-slate-400">Pergeseran tujuan pinjaman, perbedaan harga antar tipe kredit, serta lonjakan biaya penutupan &amp; discount points pada 2022</p>
          </div>

          <div className="grid grid-cols-1 xl:grid-cols-3 gap-5">
            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <h3 className="text-sm font-semibold text-slate-100">Pergeseran Bauran Tujuan Pinjaman</h3>
              <p className="text-xs text-slate-400 mb-3">Purchase, Refinance (Standard &amp; Cash-Out), dan Home Improvement</p>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={trends} margin={{ top: 10, right: 8, left: -10, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis dataKey="year" stroke="#94A3B8" tick={{ fontSize: 11 }} />
                    <YAxis stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} formatter={(val: number) => fmtInt(val)} />
                    <Legend wrapperStyle={{ fontSize: "11px" }} />
                    <Bar dataKey="purchase_count" stackId="p" name="Home Purchase" fill="#38BDF8" isAnimationActive={false} />
                    <Bar dataKey="refi_count" stackId="p" name="Refinance (All)" fill="#818CF8" isAnimationActive={false} />
                    <Bar dataKey="other_purpose_count" stackId="p" name="Home Imp. & Other" fill="#10B981" radius={[4, 4, 0, 0]} isAnimationActive={false} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <h3 className="text-sm font-semibold text-slate-100">Lonjakan Biaya Penutupan &amp; Discount Points</h3>
              <p className="text-xs text-slate-400 mb-3">Median Total Loan Costs (+43,8%) &amp; Discount Points (+99,1%) di 2022</p>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={trends} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis dataKey="year" stroke="#94A3B8" tick={{ fontSize: 11 }} />
                    <YAxis stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `$${(v / 1000).toFixed(1)}k`} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} formatter={(val: number) => fmtUsd(val)} />
                    <Legend wrapperStyle={{ fontSize: "11px" }} />
                    <Line type="monotone" dataKey="median_total_loan_costs_usd" name="Total Loan Costs" stroke="#38BDF8" strokeWidth={2.5} dot={{ r: 3.5 }} isAnimationActive={false} />
                    <Line type="monotone" dataKey="median_discount_points_usd" name="Discount Points" stroke="#F59E0B" strokeWidth={2.5} dot={{ r: 3.5 }} isAnimationActive={false} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5 flex flex-col">
              <h3 className="text-sm font-semibold text-slate-100">Ringkasan Jenis Kredit &amp; Status Conforming</h3>
              <p className="text-xs text-slate-400 mb-3">Perbandingan volume, suku bunga median, LTV, dan denial rate</p>
              <div className="overflow-x-auto flex-1">
                <table className="w-full text-xs tabular-nums">
                  <thead>
                    <tr className="text-slate-400 border-b border-slate-800">
                      <th className="text-left py-1.5 font-medium">Segmen</th>
                      <th className="text-right py-1.5 font-medium">Originated</th>
                      <th className="text-right py-1.5 font-medium">Med. Bunga</th>
                      <th className="text-right py-1.5 font-medium">Med. LTV</th>
                      <th className="text-right py-1.5 font-medium">Denial</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/70">
                    {data.loan_type_breakdown.map((lt) => (
                      <tr key={lt.loan_type}>
                        <td className="py-1.5 font-medium text-slate-200">{lt.loan_type}</td>
                        <td className="py-1.5 text-right text-slate-300">{fmtInt(lt.originated_count)}</td>
                        <td className="py-1.5 text-right text-amber-300">{fmtPct(lt.median_interest_rate_pct, 3)}</td>
                        <td className="py-1.5 text-right text-slate-300">{fmtPct(lt.median_ltv_pct, 1)}</td>
                        <td className="py-1.5 text-right text-rose-300">{fmtPct(lt.denial_rate_pct, 1)}</td>
                      </tr>
                    ))}
                    {data.conforming_breakdown.map((cb) => (
                      <tr key={cb.conforming_status} className="bg-slate-900/40">
                        <td className="py-1.5 font-medium text-sky-300">{cb.conforming_status}</td>
                        <td className="py-1.5 text-right text-slate-300">{fmtInt(cb.originated_count)}</td>
                        <td className="py-1.5 text-right text-amber-300">{fmtPct(cb.median_interest_rate_pct, 3)}</td>
                        <td className="py-1.5 text-right text-slate-300">{fmtPct(cb.median_ltv_pct, 1)}</td>
                        <td className="py-1.5 text-right text-slate-500">—</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </section>

        {/* Section 4: Underwriting Risk, Denial Reasons & Lender Concentration */}
        <section id="risiko-dti" className="space-y-4">
          <div>
            <h2 className="text-lg font-semibold text-white">Risiko Underwriting DTI, Alasan Penolakan &amp; Konsentrasi Lender</h2>
            <p className="text-xs text-slate-400">Ambang kritis DTI ≥50%, penyebab utama penolakan aplikasi, dan konsolidasi pangsa pemberi pinjaman</p>
          </div>

          <div className="grid grid-cols-1 xl:grid-cols-3 gap-5">
            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <h3 className="text-sm font-semibold text-slate-100">Denial Rate (%) Berdasarkan Bucket DTI</h3>
              <p className="text-xs text-slate-400 mb-3">Risiko penolakan melonjak ke 54,41% saat rasio utang mencapai ≥50%</p>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={data.dti_risk} margin={{ top: 10, right: 8, left: -12, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis dataKey="dti_bucket" stroke="#94A3B8" tick={{ fontSize: 10 }} />
                    <YAxis stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `${v}%`} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} formatter={(val: number) => `${val.toFixed(2)}%`} />
                    <Bar dataKey="denial_rate_pct" name="Denial Rate (%)" radius={[5, 5, 0, 0]} isAnimationActive={false}>
                      {data.dti_risk.map((entry) => (
                        <Cell
                          key={entry.dti_bucket}
                          fill={entry.dti_bucket === ">=50%" ? "#F43F5E" : entry.dti_bucket === "44%-49%" ? "#F59E0B" : "#38BDF8"}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <h3 className="text-sm font-semibold text-slate-100">Alasan Penolakan Utama (Denial Reason)</h3>
              <p className="text-xs text-slate-400 mb-3">Pangsa (%) dari total {fmtInt(k.denied_count)} aplikasi ditolak</p>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart
                    data={data.denial_reasons.slice(0, 6)}
                    layout="vertical"
                    margin={{ top: 6, right: 16, left: 20, bottom: 0 }}
                  >
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis type="number" stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `${v}%`} />
                    <YAxis type="category" dataKey="reason" stroke="#94A3B8" tick={{ fontSize: 10.5 }} width={130} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} formatter={(val: number) => `${val.toFixed(2)}%`} />
                    <Bar dataKey="share_pct" name="Pangsa Penolakan (%)" fill="#818CF8" radius={[0, 4, 4, 0]} isAnimationActive={false} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5">
              <h3 className="text-sm font-semibold text-slate-100">Konsentrasi Pemberi Pinjaman (Top-5 Share &amp; HHI)</h3>
              <p className="text-xs text-slate-400 mb-3">Konsolidasi meningkat tajam pada 2022 saat volume menyusut</p>
              <div className="h-64 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <ComposedChart data={trends} margin={{ top: 10, right: 10, left: -12, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis dataKey="year" stroke="#94A3B8" tick={{ fontSize: 11 }} />
                    <YAxis yAxisId="left" stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `${v}%`} />
                    <YAxis yAxisId="right" orientation="right" stroke="#F59E0B" tick={{ fontSize: 11 }} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} />
                    <Legend wrapperStyle={{ fontSize: "11px" }} />
                    <Bar yAxisId="left" dataKey="top5_share_pct" name="Top-5 Share (%)" fill="#10B981" radius={[4, 4, 0, 0]} isAnimationActive={false} />
                    <Line yAxisId="right" type="monotone" dataKey="hhi_index" name="HHI Index" stroke="#F59E0B" strokeWidth={2.5} dot={{ r: 4 }} isAnimationActive={false} />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        </section>

        {/* Section 5: Geographic Distribution & County Table */}
        <section id="geografi" className="space-y-4">
          <div>
            <h2 className="text-lg font-semibold text-white">Geografi &amp; Tabel Detail 29 County Utah</h2>
            <p className="text-xs text-slate-400">Kontribusi Wasatch Front Core (75,8%), koridor pertumbuhan tinggi, serta variasi nilai properti dan tingkat penolakan per county</p>
          </div>

          <div className="grid grid-cols-1 gap-5">
            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5 flex flex-col">
              <h3 className="text-sm font-semibold text-slate-100">Top 10 County Utah (Jumlah Originated Loans)</h3>
              <p className="text-xs text-slate-400 mb-3">Salt Lake &amp; Utah County mendominasi lebih dari separuh pasar negara bagian</p>
              <div className="h-72 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart
                    data={data.county_table.slice(0, 10)}
                    layout="vertical"
                    margin={{ top: 4, right: 16, left: 10, bottom: 0 }}
                  >
                    <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
                    <XAxis type="number" stroke="#94A3B8" tick={{ fontSize: 11 }} tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`} />
                    <YAxis type="category" dataKey="county_name" stroke="#94A3B8" tick={{ fontSize: 11 }} width={85} />
                    <Tooltip contentStyle={TOOLTIP_STYLE} formatter={(val: number) => fmtInt(val)} />
                    <Bar dataKey="originated_count" name="Originated Loans" fill="#38BDF8" radius={[0, 4, 4, 0]} isAnimationActive={false} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="bg-[#0F1624] border border-slate-800/90 rounded-xl p-5 flex flex-col">
              <div className="flex flex-wrap items-center justify-between gap-2 mb-3">
                <div>
                  <h3 className="text-sm font-semibold text-slate-100">Tabel Kinerja Seluruh County ({filteredCounties.length} County)</h3>
                  <p className="text-xs text-slate-400">Urut berdasarkan volume pinjaman terealisasi</p>
                </div>
                <div className="relative">
                  <Search className="w-3.5 h-3.5 text-slate-400 absolute left-2.5 top-2" />
                  <input
                    type="text"
                    value={countySearch}
                    onChange={(e) => setCountySearch(e.target.value)}
                    placeholder="Cari county atau wilayah..."
                    className="bg-[#11192B] border border-slate-700/80 rounded-lg pl-8 pr-3 py-1 text-xs text-slate-100 placeholder-slate-500 focus:outline-none focus:border-sky-500"
                  />
                </div>
              </div>

              <div className="overflow-x-auto border border-slate-800/80 rounded-lg">
                <table className="w-full text-[11px] tabular-nums">
                  <thead className="bg-[#0B1220] text-slate-400">
                    <tr>
                      <th className="text-left px-3 py-2 font-medium">County</th>
                      <th className="text-left px-3 py-2 font-medium">Wilayah</th>
                      <th className="text-right px-3 py-2 font-medium">Originated</th>
                      <th className="text-right px-3 py-2 font-medium">Pangsa</th>
                      <th className="text-right px-3 py-2 font-medium">Volume</th>
                      <th className="text-right px-3 py-2 font-medium">Med. Loan</th>
                      <th className="text-right px-3 py-2 font-medium">Med. Rate</th>
                      <th className="text-right px-3 py-2 font-medium">Denial</th>
                      <th className="text-right px-3 py-2 font-medium">2018→2022</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60">
                    {filteredCounties.map((c) => (
                      <tr key={c.county_name} className="hover:bg-slate-800/35">
                        <td className="px-3 py-2 font-medium text-slate-100">{c.county_name}</td>
                        <td className="px-3 py-2 text-slate-400">{c.utah_region}</td>
                        <td className="px-3 py-2 text-right text-slate-200">{fmtInt(c.originated_count)}</td>
                        <td className="px-3 py-2 text-right text-sky-300">{fmtPct(c.share_pct, 2)}</td>
                        <td className="px-3 py-2 text-right text-slate-300">{fmtUsdCompact(c.originated_volume_usd)}</td>
                        <td className="px-3 py-2 text-right text-slate-300">{fmtUsd(c.median_loan_amount_usd)}</td>
                        <td className="px-3 py-2 text-right text-amber-300">{fmtPct(c.median_interest_rate_pct, 2)}</td>
                        <td className="px-3 py-2 text-right text-rose-300">{fmtPct(c.denial_rate_pct, 1)}</td>
                        <td className="px-3 py-2 text-right font-medium">
                          {c.change_2018_2022_pct == null ? (
                            "—"
                          ) : c.change_2018_2022_pct >= 0 ? (
                            <span className="inline-flex items-center text-emerald-400">
                              <ArrowUpRight className="w-3 h-3 mr-0.5" />+{c.change_2018_2022_pct.toFixed(1)}%
                            </span>
                          ) : (
                            <span className="inline-flex items-center text-rose-400">
                              <ArrowDownRight className="w-3 h-3 mr-0.5" />{c.change_2018_2022_pct.toFixed(1)}%
                            </span>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </section>

        {/* Section 6: Insights, Recommendations & Methodology Context */}
        <section id="insights" className="grid grid-cols-1 xl:grid-cols-12 gap-5 pb-4">
          <div className="xl:col-span-4 bg-[#0F1624] border border-slate-800/90 rounded-xl p-5 space-y-3">
            <h3 className="text-sm font-semibold text-sky-300">Insights Bisnis Terbukti</h3>
            <ul className="space-y-2.5 text-xs text-slate-300 leading-relaxed">
              <li>
                <strong className="text-white">1. Siklus Boom–Kontraksi Berpusat pada Refinancing:</strong> Pangsa <em>Refinancing</em> memuncak di 65,80% (2020) dan menyusut menjadi 34,21% (2022), memicu penurunan total realisasi kredit -46,3% pada 2022.
              </li>
              <li>
                <strong className="text-white">2. Kejutan Bunga &amp; Biaya Penutupan 2022:</strong> Median bunga melonjak +163,5 bps (2,99% → 4,625%; Home Purchase 4,99%), disertai lonjakan median total biaya pinjaman +43,8% ($5.474) dan <em>discount points</em> +99,1% ($3.135).
              </li>
              <li>
                <strong className="text-white">3. Jurang Risiko DTI ≥50%:</strong> Tingkat penolakan bertahan di ~8,1%–8,5% pada DTI &lt;44%, lalu melonjak menjadi 54,41% pada DTI ≥50% (χ² = 168.758, p &lt; 0,0001).
              </li>
              <li>
                <strong className="text-white">4. Konsolidasi Pasar &amp; Pergeseran Geografis:</strong> HHI konsentrasi lender naik dari 303 (2020) ke 453 (2022), sementara Utah (+22,6%), Washington (+24,6%), dan Iron (+38,4%) melampaui pertumbuhan Salt Lake (-2,1%).
              </li>
            </ul>
          </div>

          <div className="xl:col-span-4 bg-[#0F1624] border border-slate-800/90 rounded-xl p-5 space-y-3">
            <h3 className="text-sm font-semibold text-emerald-300">Rekomendasi Strategis &amp; Aksi</h3>
            <ul className="space-y-2.5 text-xs text-slate-300 leading-relaxed">
              <li>
                <strong className="text-white">[Prioritas Tinggi] Paket Kredit Era Bunga Tinggi:</strong> Fokus pada produk <em>Home Purchase</em>, renovasi/ekuitas (<em>Home Improvement</em> tumbuh +91,6% sejak 2018), serta opsi <em>rate buydown</em> yang transparan bagi pembeli rumah pertama.
              </li>
              <li>
                <strong className="text-white">[Prioritas Tinggi] Pra-Kualifikasi DTI &amp; Kredit:</strong> Implementasikan simulasi DTI otomatis sebelum pengajuan penuh guna menekan penolakan dari DTI (29,89% kasus) dan riwayat kredit (21,75%).
              </li>
              <li>
                <strong className="text-white">[Prioritas Menengah] Alokasi Ekspansi Regional:</strong> Prioritaskan kapasitas pemasaran di koridor pertumbuhan tinggi (Utah, Washington, Cache, Iron) serta evaluasi segmen <em>Jumbo</em> yang tumbuh 3x lipat.
              </li>
              <li>
                <strong className="text-white">[Prioritas Menengah] Pemantauan Kinerja Bulanan:</strong> Lengkapi pelacakan internal dengan data bulanan guna memisahkan efek pergerakan suku bunga pasar intra-tahun.
              </li>
            </ul>
          </div>

          <div className="xl:col-span-4 bg-[#0F1624] border border-slate-800/90 rounded-xl p-5 space-y-2.5">
            <div className="flex items-center gap-2 text-sm font-semibold text-slate-200">
              <Info className="w-4 h-4 text-sky-400" />
              <h3>Konteks Data, Definisi &amp; Keterbatasan</h3>
            </div>
            <div className="text-xs text-slate-400 space-y-2 leading-relaxed">
              <p>
                <strong className="text-slate-200">Definisi Pool:</strong> <em>Originated Loans</em> (<code className="text-sky-300">action_taken=1</code>, N=933.105) dipisahkan secara ketat dari <em>Purchased Loans</em> (<code className="text-sky-300">action_taken=6</code>, N=165.278). <em>Denial Rate</em> dihitung terhadap <em>Decision Pool</em> (<code className="text-sky-300">1, 2, 3</code>).
              </p>
              <p>
                <strong className="text-slate-200">Penanganan Outlier:</strong> Seluruh nilai nominal menggunakan <strong>median</strong> agar tahan terhadap kemencengan multifamili; 1.878 duplikat persis dan anomali input (&lt;0,03% entri bunga/LTV) telah dibersihkan.
              </p>
              <p>
                <strong className="text-slate-200">Keterbatasan:</strong> Dataset memiliki granularitas tahunan (tanpa bulan pencairan), kode lender anonim (<em>LEI</em>), dan bersifat observasional sehingga hubungan antar variabel menunjukkan asosiasi statistik, bukan klaim kausalitas langsung.
              </p>
            </div>
          </div>
        </section>
      </main>
    </div>
  );
}
