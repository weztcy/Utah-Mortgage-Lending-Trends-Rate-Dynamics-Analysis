# Portfolio Project Data — Utah Mortgage Lending Trends & Rate Dynamics Analysis

- **Category:** `data-analysis` (`Data Analytics`)
- **Accent Color:** `emerald`
- **Target Assets Folder:** `public/images/projects/utah_mortgage_lending_trends/`
- **Required Local Images:** `banner.webp`, `slide01.webp`, `slide02.webp`, `slide03.webp`, `slide04.webp`, `slide05.webp`, `slide06.webp`, `slide07.webp`, `slide08.webp`, `slide09.webp`, `slide10.webp`, `slide11.webp`, `slide12.webp`, `slide13.webp`, `slide14.webp`, `slide15.webp`

## TypeScript Data (`ProjectCaseStudy`)

```typescript
{
  "id": "utah-mortgage-lending-trends-rate-dynamics-analysis",
  "code": "PRO-98 // DA-24",
  "title": "Utah Mortgage Lending Trends & Rate Dynamics Analysis",
  "category": "data-analysis",
  "categoryLabel": "Data Analytics",
  "year": "2026",
  "status": "Completed",
  "accentColor": "emerald",
  "repoUrl": "https://github.com/weztcy/Utah-Mortgage-Lending-Trends-Rate-Dynamics-Analysis",
  "license": "MIT License",
  "banner": "/images/projects/utah_mortgage_lending_trends/banner.webp",
  "summary": "End-to-end Utah HMDA mortgage analytics (2018-2022) tracking rate dynamics, closing-cost inflation, DTI denial cliffs, and 29-county lending trends.",
  "projectDescription": "Analyzes 1.55M Utah HMDA mortgage records (2018-2022) across 29 counties using Python, SciPy, FastAPI, and Next.js. Separates 933,105 funded originations ($274.77B) from purchased loans to quantify the 2022 rate shock, closing-cost surge, and DTI denial cliffs.",
  "architectureSummary": "5 Raw HMDA CSVs -> Python ETL & Range Gating -> Apache Parquet -> SciPy Statistical Engine & FastAPI -> Next.js Recharts Dashboard",
  "techStack": [
    "Python",
    "Pandas",
    "NumPy",
    "PyArrow",
    "SciPy",
    "FastAPI",
    "Uvicorn",
    "Next.js",
    "React",
    "TypeScript",
    "Tailwind CSS",
    "Recharts",
    "Apache Parquet",
    "Canva"
  ],
  "telemetryMatrix": {
    "projectType": "Python Analytics & Interactive Dashboard",
    "targetPlatform": "Next.js Web App & FastAPI REST Service",
    "primaryDomain": "Residential Mortgage & Housing Finance",
    "architecturePipeline": "CSV -> Parquet -> SciPy -> FastAPI -> UI",
    "testingAndAudit": "Verified",
    "projectStatus": "Completed",
    "projectYear": "2026"
  },
  "dataAnalyticsProjectInfo": {
    "projectType": "Longitudinal Market Analytics & Interactive BI App",
    "developmentStatus": "Completed",
    "analysisYear": "2026",
    "dataDomain": "Residential Mortgage & Housing Finance",
    "projectCategory": "Data Analytics"
  },
  "dataAnalyticsBusinessContext": "Between 2018 and 2022, Utah's mortgage market swung from historic ultra-low rate refinancing (65.80% share in 2020) to a sharp 2022 monetary tightening shock (+163.5 bps). Rising property values (+72.1%), doubling discount points, and higher denial rates created acute affordability and underwriting pressures.",
  "dataAnalyticsAnalyticalObjectives": [
    {
      "title": "Measure Multi-Year Origination & Volume Cycles",
      "description": "Quantify funded mortgage originations, total credit dollar volume, and pull-through conversion separately from secondary-market loan purchases across 2018-2022.",
      "targetMetric": "933,105 Originated Loans ($274.77B)"
    },
    {
      "title": "Track Loan Purpose & Conforming Mix Shifts",
      "description": "Evaluate how Home Purchase, Refinancing, Cash-Out Refinancing, Home Improvement, and Non-Conforming (Jumbo) shares responded to changing rate regimes.",
      "targetMetric": "Refi Share (65.80% to 34.21%) & Jumbo (6.22%)"
    },
    {
      "title": "Quantify Interest Rate, Spread & Cost Inflation",
      "description": "Assess shifts in contractual interest rates, APOR rate spreads, total closing costs, and discount points usage between low-rate and tightening periods.",
      "targetMetric": "Median Rate (+163.5 bps) & Loan Costs ($5,473.56)"
    },
    {
      "title": "Isolate Underwriting Risk Cliffs & Denial Drivers",
      "description": "Measure approval and denial disparities across DTI buckets, LTV segments, and loan types, alongside regulatory denial reasons and lender HHI concentration.",
      "targetMetric": "DTI >=50% Denial Rate (54.41%) & HHI (453.42)"
    },
    {
      "title": "Map 29-County Regional Growth Divergence",
      "description": "Compare lending concentration, loan sizes, property values, and 2018-2022 growth across Wasatch Front Core, High-Growth Metro Ring, and Rural counties.",
      "targetMetric": "29 Utah Counties (Wasatch Front 75.79%)"
    }
  ],
  "dataAnalyticsDatasetOverview": {
    "dataSource": "FFIEC / CFPB Home Mortgage Disclosure Act (HMDA) Loan/Application Register (Utah)",
    "dataPeriod": "2018 - 2022 (Annual Reporting Cycles)",
    "recordsCount": "1,549,537 Raw Records (1,547,659 Cleaned)",
    "variablesCount": "99 Raw Attributes (83 Transformed Columns)",
    "description": "Five annual Utah HMDA CSV extracts covering 1,067 unique reporting institutions (LEIs) across all 29 Utah counties, structured into 933,105 funded originations, 165,278 secondary-market purchases, and 1,126,395 underwriting decisions."
  },
  "dataAnalyticsDataPreparation": [
    {
      "step": "01",
      "title": "Multi-Year Schema Audit & Exact Deduplication",
      "description": "Verified 100% identical 99-column schemas across all five annual CSVs ingested as strings to preserve FIPS leading zeros, and dropped 1,878 exact full-row duplicates.",
      "badge": "Deduplication"
    },
    {
      "step": "02",
      "title": "Range Gating & Sentinel Code Sanitization",
      "description": "Coerced NA/Exempt strings to NaN, mapped age sentinel codes (8888/9999), and nullified extreme input errors including 343 invalid rates (up to 20,625%), 255 LTV values >200% (up to 39,000,000%), and 23 extreme non-multifamily loan outliers.",
      "badge": "Range Validation"
    },
    {
      "step": "03",
      "title": "Underwriting Pool Flag Engineering",
      "description": "Constructed mutually explicit boolean masks isolating Originated Loans (action_taken = 1), Purchased Loans (6), Decision Pool (1, 2, 3), and Application Pool (1 to 5) to prevent secondary-market distortion.",
      "badge": "Pool Isolation"
    },
    {
      "step": "04",
      "title": "Geographic, DTI & Financial Feature Engineering",
      "description": "Scaled income to full USD, mapped 29 Utah counties into 3 regional tiers, standardized mixed DTI strings into ordered buckets and midpoints, derived loan-to-income and closing-cost bps ratios, and wrote compressed 88.48 MB Apache Parquet.",
      "badge": "Feature Engineering"
    }
  ],
  "analyticalMethodology": {
    "summary": "Due to extreme right-skewness in monetary variables (loan amount skewness 72.47) and multi-modal rate shifts, the pipeline pairs outlier-resistant medians and quartiles with non-parametric SciPy tests (Kruskal-Wallis H, Mann-Whitney U, Chi-Square, and Spearman) across strict underwriting pools.",
    "methods": [
      {
        "name": "Distribution-Aware Non-Parametric Testing",
        "description": "Applied Kruskal-Wallis H across 2018-2022 rates (H = 422,949.91, p < 0.0001) and Mann-Whitney U tests comparing 2021 vs. 2022 rates and 2022 Home Purchase vs. Refinancing rates.",
        "badge": "Hypothesis Testing"
      },
      {
        "name": "Categorical Underwriting Association",
        "description": "Executed Chi-Square independence testing across ordered DTI buckets versus loan denial outcomes (chi2 = 168,758.18, dof = 5, p < 0.0001) inside the 1.13M-record decision pool.",
        "badge": "Contingency Analysis"
      },
      {
        "name": "Rank Correlation & Cost Elasticity",
        "description": "Evaluated monotonic relationships across loan costs, discount points, LTV, income, and rate spread using Spearman rank correlation (total costs vs. points rho = +0.6834).",
        "badge": "Rank Correlation"
      },
      {
        "name": "Market Concentration Indexing (HHI)",
        "description": "Calculated annual Herfindahl-Hirschman Index (HHI) and Top-5/Top-10 market shares across 1,067 LEIs to track lender consolidation during the 2022 market contraction.",
        "badge": "Market Structure"
      }
    ]
  },
  "analysisWorkflow": {
    "summary": "Ten-stage end-to-end analytical lifecycle progressing from raw 5-year HMDA profiling and Parquet engineering to SciPy hypothesis validation, live FastAPI/Next.js dashboarding, and executive reporting.",
    "steps": [
      {
        "stepNumber": "01",
        "phase": "Business Framing",
        "title": "Define Lending Cycle KPIs & Scope",
        "description": "Formulated five analytical questions (Q1-Q5) and separated funded originations from secondary-market loan purchases."
      },
      {
        "stepNumber": "02",
        "phase": "Data Profiling",
        "title": "Audit 1.55M Rows & Missingness",
        "description": "Profiled all 99 columns via 01_profile_hmda.py, quantifying NA/Exempt rates, IQR outliers, and 29 non-Utah FIPS anomalies."
      },
      {
        "stepNumber": "03",
        "phase": "ETL & Cleaning",
        "title": "Sanitize & Build Parquet Layer",
        "description": "Executed deduplication, range gating, HMDA label decoding, and 29-county mapping into an 88.48 MB Parquet store."
      },
      {
        "stepNumber": "04",
        "phase": "EDA & Testing",
        "title": "Compute Distributions & SciPy Tests",
        "description": "Generated annual rate histograms, correlation matrices, county metrics, HHI trends, and five formal statistical tests."
      },
      {
        "stepNumber": "05",
        "phase": "BI Engineering",
        "title": "Deploy FastAPI & Next.js Dashboard",
        "description": "Built a live-filtered FastAPI backend and dark-mode Next.js/Recharts dashboard with 6 global slicers and 29-county search."
      },
      {
        "stepNumber": "06",
        "phase": "Executive Reporting",
        "title": "Deliver 15-Slide Presentation & Roadmap",
        "description": "Synthesized verified findings into a 15-slide Canva/PPTX/PDF executive deck with prioritized lending recommendations."
      }
    ]
  },
  "dataAnalyticsPresentationSlides": [
    {
      "slideNumber": 1,
      "title": "Cover & Project Scope — Utah Mortgage Lending Trends & Rate Dynamics Analysis",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide01.webp"
    },
    {
      "slideNumber": 2,
      "title": "Executive Summary — Five Key Signals Across the 2018-2022 Cycle",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide02.webp"
    },
    {
      "slideNumber": 3,
      "title": "Business Context & Problem Statement — Refinance Boom to Affordability Squeeze",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide03.webp"
    },
    {
      "slideNumber": 4,
      "title": "Business Objectives & Analytical Questions (Q1-Q5)",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide04.webp"
    },
    {
      "slideNumber": 5,
      "title": "Dataset Overview & Analytical Populations (Originated, Purchased, Decision Pool)",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide05.webp"
    },
    {
      "slideNumber": 6,
      "title": "Data Quality & Preparation Pipeline (1.55M Raw to 1.547M Clean)",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide06.webp"
    },
    {
      "slideNumber": 7,
      "title": "Analytical Methodology & Non-Parametric Testing Framework",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide07.webp"
    },
    {
      "slideNumber": 8,
      "title": "Overall 5-Year Performance Overview ($274.77B Originated Volume)",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide08.webp"
    },
    {
      "slideNumber": 9,
      "title": "Volume Cycle & Product Mix Shift (Refinancing, Home Improvement, Jumbo)",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide09.webp"
    },
    {
      "slideNumber": 10,
      "title": "Interest Rate Dynamics & Closing-Cost Pressure (+163.5 bps & Discount Points)",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide10.webp"
    },
    {
      "slideNumber": 11,
      "title": "DTI Risk Cliff, Top Denial Reasons, Lender HHI & 29-County Geography",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide11.webp"
    },
    {
      "slideNumber": 12,
      "title": "Business Insights & Strategic Implications (Affordability, Access, Consolidation)",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide12.webp"
    },
    {
      "slideNumber": 13,
      "title": "Business Recommendations & Prioritized Action Plan",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide13.webp"
    },
    {
      "slideNumber": 14,
      "title": "Conclusion & Operational Next Steps",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide14.webp"
    },
    {
      "slideNumber": 15,
      "title": "Appendix — Statistical Test Reference & HMDA Definitions",
      "imageUrl": "/images/projects/utah_mortgage_lending_trends/slide15.webp"
    }
  ],
  "dataAnalyticsKeyFindings": [
    {
      "metricValue": "-46.3%",
      "metricLabel": "2022 Origination Contraction",
      "title": "Refinance Collapse Drove 2022 Volume Contraction",
      "description": "Funded originations peaked at 270,787 in 2020 (65.80% refinancing share) before dropping from 246,805 in 2021 to 132,531 in 2022 as refinancing fell to 34.21%.",
      "impactTag": "Volume Volatility"
    },
    {
      "metricValue": "+163.5 bps",
      "metricLabel": "2021-2022 Rate Surge",
      "title": "Sharp Rate Tightening Hit Homebuyers Hardest",
      "description": "Median contractual rates jumped from 2.990% (2021) to 4.625% (2022), with 2022 Home Purchase loans carrying a 4.990% median rate versus 4.060% for refinancing (p < 0.0001).",
      "impactTag": "Rate Dynamics"
    },
    {
      "metricValue": "+99.1%",
      "metricLabel": "Discount Points Surge",
      "title": "Closing Costs & Buydown Points Nearly Doubled in 2022",
      "description": "Median total loan costs jumped +43.8% to $5,473.56 ($6,674.16 for Home Purchase) while median discount points rose from $1,575 to $3,135 (Spearman rho = +0.6834).",
      "impactTag": "Cost Pressure"
    },
    {
      "metricValue": "54.41%",
      "metricLabel": "DTI >=50% Denial Rate",
      "title": "DTI >=50% Threshold Forms Primary Underwriting Cliff",
      "description": "Denial rates held steady at 8.09%-8.47% below 44% DTI before spiking to 54.41% above 50% DTI (chi2 = 168,758.18, p < 0.0001), making DTI the #1 denial reason (29.89%).",
      "impactTag": "Credit Risk"
    },
    {
      "metricValue": "+72.1%",
      "metricLabel": "Property Value Growth",
      "title": "Property Inflation Outpaced Income 2.2x, Fueling Jumbo Share",
      "description": "Median property values surged from $305,000 (2018) to $525,000 (2022) versus +32.9% income growth ($79K to $105K), lifting Non-Conforming Jumbo share from 1.96% (2020) to 6.22% (2022).",
      "impactTag": "Affordability"
    },
    {
      "metricValue": "39.59%",
      "metricLabel": "2022 Top-5 Lender Share",
      "title": "Market Contraction Accelerated Lender Consolidation",
      "description": "Active originating lenders fell from 583 (2021) to 551 (2022) as Top-5 market share rose from 31.94% (2020) to 39.59% (2022) and HHI climbed from 302.95 to 453.42.",
      "impactTag": "Market Structure"
    },
    {
      "metricValue": "+91.6%",
      "metricLabel": "Home Improvement Growth",
      "title": "Home Improvement & Outer Corridors Buffered Market Contraction",
      "description": "Home Improvement originations rose steadily from 10,975 (2018) to 21,031 (2022), while Utah (+22.55%), Washington (+24.55%), and Iron (+38.43%) counties outpaced Salt Lake (-2.10%).",
      "impactTag": "Growth Pockets"
    }
  ],
  "recommendationsAndConclusion": {
    "recommendations": [
      {
        "title": "Diversify Product Mix Toward Home Purchase, Equity & Buydowns",
        "action": "Expand Home Improvement/HELOC offerings for rate-locked homeowners (+91.6% segment growth) and structure transparent 2-1 or permanent rate-buydown packages for Home Purchase borrowers.",
        "priority": "HIGH"
      },
      {
        "title": "Deploy Automated Pre-Application DTI & Document Screening",
        "action": "Integrate early DTI simulation and upfront income/asset verification checklists prior to formal underwriting to reduce avoidable denials from DTI >=50% (29.89%) and incomplete files (10.61%).",
        "priority": "HIGH"
      },
      {
        "title": "Target High-Growth Counties & Conservative-LTV Jumbo Lending",
        "action": "Reallocate marketing capacity and builder partnerships to Utah, Washington, Cache, and Iron counties while offering competitively priced Jumbo products anchored near 75% median LTV.",
        "priority": "MEDIUM"
      },
      {
        "title": "Implement Monthly Internal Rate-Lock & Points Telemetry",
        "action": "Complement annual HMDA disclosures with monthly LOS tracking of lock-in rates, credit scores, and buydown elasticity to eliminate intra-year time-aggregation bias.",
        "priority": "STRATEGIC"
      }
    ],
    "conclusion": "Utah's 2018-2022 lending cycle demonstrates that rate-sensitive volume swings require proactive portfolio diversification into Home Purchase and Home Improvement products, paired with early DTI pre-qualification and regional targeting across high-growth corridors to sustain pull-through resilience."
  },
  "dataAnalyticsSupportingFiles": [
    {
      "name": "01_profile_hmda.py",
      "format": "PY"
    },
    {
      "name": "02_clean_and_transform.py",
      "format": "PY"
    },
    {
      "name": "03_eda_and_analysis.py",
      "format": "PY"
    },
    {
      "name": "dashboard/python/backend/main.py",
      "format": "PY"
    },
    {
      "name": "dashboard/python/frontend/src/components/DashboardView.tsx",
      "format": "TSX"
    },
    {
      "name": "dashboard/exports/dashboard_full-page.png",
      "format": "PNG"
    },
    {
      "name": "Utah Mortgage Lending Trends & Rate Dynamics Analysis.pptx",
      "format": "PPTX"
    },
    {
      "name": "Utah Mortgage Lending Trends & Rate Dynamics Analysis.pdf",
      "format": "PDF"
    },
    {
      "name": "eda_and_analysis_results.json",
      "format": "JSON"
    }
  ]
}
```
