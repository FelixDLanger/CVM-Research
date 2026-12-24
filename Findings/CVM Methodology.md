# Concentric Value Model — Empirical Methodology

**Document version:** 1.2 (2026-12-24), corrects version 1.0 (2026-05-31)

Versions 1.1 and 1.2 bring this document in line with the code and the archived panel that produced the results: number of sectors (1), data coverage (2.1), beta and prices (2.4), layer weights (3.1), quartile cutoffs (3.2), regime dummies (3.3), and the treatment of overlapping returns (4.1, 4.5). No result was changed by these edits. The corrections to the results are in `CVM Findings.md`.

-----

## 1. Research Design

This study tests whether the Concentric Value Model (CVM) — a 10-dimension framework for quantitative quality classification of publicly traded firms — produces statistically significant differential forward returns at the firm level and the sector level.

The empirical strategy uses an unbalanced quarterly panel of 200 large-cap firms across 11 industry sectors, observed over 2016-Q1 through 2025-Q4 (40 quarters). 35 of these quarter-ends have both scores and a complete one-year forward return; the last is March 31, 2025. The primary analysis is restricted to the US sub-sample (100 firms) where data quality permits clean per-firm inference. The full 200-firm global panel is used as a robustness check. Usable data outside the US is thin: 3,260 of the 3,668 regression observations are US firms.

For each firm-quarter observation, scoring on the 10 CVM dimensions is performed using a Python implementation of the production scoring engine, which itself was validated against the public web tool’s JavaScript engine on 18 reference cases (100% parity). The framework produces a composite score on a 0-100 scale, with quartiles assigned by fixed score cutoffs (Section 3.2).

The dependent variable is the 1-year forward total return measured from the as-of date, computed from adjusted close prices over 252 business days. It is measured at every quarter-end, so consecutive observations overlap by three of four quarters (Section 4.1).

-----

## 2. Data Sources

### 2.1 Firm-Level Fundamental Data

Quarterly fundamental data for 6 of the 10 CVM dimensions (macro environment, financial metrics, financial engineering, technology adoption, strategic transformation, market dynamics) is sourced from SimFin’s bulk US, EU, and Asia datasets via paid Start tier subscription. Coverage:

- Reporting quarters: 40 per firm (2016-Q1 through 2025-Q4)
- Fundamental coverage: 51.3% of the 8,000 firm-quarters have a market capitalization (US: 91.2%), 38.3% an operating margin (US: 70.4%), and 27.4% all seven ratios used (US: 50.3%). Where an input is missing, the score stays at its sector baseline
- Forward-return coverage: 47.2% of firm-quarters have a realized 1-year forward return (US: 84.0%)
- Validation: independent recomputation against publicly available financial data confirmed accuracy on a random sample of 20 firms

Raw data is cached to Google Drive and reproduced from local cache for replication purposes.

### 2.2 Ownership Data

Insider ownership percentage (D6 management stake) and institutional ownership percentage (D7 ownership structure) are obtained from yfinance snapshots of Yahoo Finance fundamentals data, restricted to US firms. Coverage: ~49% of observations for both dimensions. Non-US firms retain sector-tier baseline scores on these dimensions.

**Important methodological note:** ownership values are a single snapshot per firm, taken when the panel was built (May 2026) and held constant across the study period. Past observations therefore contain later information. The cross-sectional ranking (which firms have more institutional ownership) is the source of variation in quartile assignment. Within-firm time-series variation in ownership is NOT captured by this data source. Building true historical 13F-aggregated institutional ownership would require fanning out across thousands of filer-level filings per quarter, which was not feasible within the study’s data-collection constraints.

### 2.3 Sector-Tier Dimensions

Two CVM dimensions are derived from sector-tier baselines refreshed annually from public aggregators:

- **D8 (culture purpose):** Glassdoor sector aggregates of median employer rating, calibrated to a 0-100 scale where higher reflects stronger reported organizational culture.
- **D9 (progressive practices):** Sustainalytics annual industry ESG aggregate scores, inverted to a 0-100 scale where higher reflects lower ESG risk. Anchored to publicly available 2024 sector reports; refreshed annually.

Both dimensions are “semi-live”: firms of one sector share the same baseline for a given annual cohort, while baselines differ across sectors. Small differences within a sector come from the engine’s size and country adjustments and from a fixed per-ticker offset, which it adds to every dimension so that two firms do not score identically (at most 2 points with firm data, 6 without). The offset carries no information about the firm. This is a known limitation discussed in Section 6.

### 2.4 Market Data

Adjusted close prices and shares outstanding are taken from SimFin. Beta is the slope of daily returns on SPY over the trailing 252 trading days, or on the equal-weighted universe where SPY is not available; the source used is recorded in `panel_metadata.json`. Market capitalization, P/E and P/B use the dividend-adjusted price on the as-of date, which understates past values for firms that have paid dividends since.

### 2.5 Universe Construction

The 200-firm universe was constructed by selecting 100 largest US S&P 500 firms by market capitalization, 50 European Stoxx + UK FTSE constituents, 30 APAC ex-Japan large-caps, and 20 Japan Nikkei 225 constituents, with ~2.5% tail for sector balance. The universe was finalized after data-availability checks: Fiserv was excluded due to absence in SimFin Start tier bulk data despite multiple ticker variants; Marsh & McLennan was updated to its current ticker MRSH following the 2025 rebrand.

-----

## 3. Variable Construction

### 3.1 Composite Score

The composite score is computed as the weighted average of the 10 dimension scores, with weights derived from the CVM theoretical framework:

- Macroeconomic trends: 10% (macro environment)
- Financial architecture: 20% (financial metrics, financial engineering)
- Corporate positioning: 22% (technology adoption, strategic transformation)
- Governance structure: 25% (management stake, ownership structure)
- Organizational core: 18% (culture purpose, progressive practices)
- Market dynamics: 5% (market dynamics)

These are the weights in `cvm_research/scoring.py`, with which every result was produced. The paper and, since October 2026, the public tool use 25% for corporate positioning and 15% for the organizational core. In the panel, the difference moves the composite by 0.2 points on average and 1.3 at most, and the sector rules and the composite regression lead to the same conclusions with either set.

The layer weights are theory-driven and not derived from empirical data.

### 3.2 Quartile Assignment

Firms are assigned by fixed cutoffs of the composite score: Q1 from 70, Q2 from 58, Q3 from 45, and Q4 below 45. “Quartile” is therefore a label, not a quarter of the sample. The groups differ widely in size, and Q4 contains only five US observations.

### 3.3 Regime Dummies

Two regime dummies control for market conditions in the pooled regressions:

- **COVID:** 2020-Q1 through 2020-Q4
- **Inflation and rate hikes:** 2022-Q1 through 2023-Q2

The sub-period analysis (Section 4.3) splits the sample into three wider windows:

- **Pre-COVID:** 2016 through 2019
- **COVID era:** 2020 through 2021
- **Inflation+:** 2022 onward

-----

## 4. Econometric Specification

### 4.1 Continuous Composite Regression

The primary specification regresses 1-year forward returns on the composite score with standard asset-pricing controls:

```
forward_return_pct ~ composite
                   + C(sector)
                   + C(country)
                   + log_mcap
                   + beta
                   + covid_regime
                   + inflation_regime
```

Standard errors are clustered by as-of quarter, which allows for correlation between firms in the same quarter. It does not cover the correlation between neighboring quarters that overlapping one-year returns create, so p-values based on them are too small. The findings therefore also report Driscoll-Kraay standard errors with three lags, which cover both. Country fixed effect is omitted in US-only regressions due to zero variance.

### 4.2 Quartile Dummy Regression

A parallel specification uses quartile membership as the explanatory variable:

```
forward_return_pct ~ C(quartile, Treatment(reference='Q4'))
                   + [same controls as above]
```

Quartile coefficients are interpreted as differential forward returns versus the reference quartile.

### 4.3 Sub-Period Decomposition

The quartile dummy regression is re-estimated separately within each of the three windows. With 8 to 16 quarter-ends per window and very few observations in the reference group, these estimates are descriptive.

### 4.4 Robustness Specifications

Six robustness checks probe the sensitivity of headline findings:

1. **Top-20 composition audit** — examines whether high-composite firms are concentrated in AI/mega-cap names that drove cap-weighted index returns.
1. **Correlation matrix** — reports composite × log_mcap, composite × beta, and composite × forward_return raw correlations.
1. **No-beta regression** — re-runs continuous specification excluding beta to test signal absorption.
1. **No-size regression** — same test for log_mcap.
1. **No-sector-FE regression** — tests whether sector identity is absorbing the framework’s signal.
1. **Equal-weighted vs cap-weighted quartile spreads** — tests robustness to weighting scheme.

Three additional refinements provide alternative bucket specifications:

1. **Above-median vs below-median binary** — preserves quartile assignment but pools Q1+Q2 against Q3+Q4 to address Q4 sparsity.
1. **Tercile regression** — re-buckets sample into thirds for higher statistical power.
1. **Composite excluding D8 and D9** — rebuilds composite from 8 per-firm dimensions only to isolate sector-tier baseline contamination.

### 4.5 Sector Portfolio Backtest

A sector-allocation backtest applies three allocation rules to the panel, testing whether sector-level CVM scores translate to portfolio outperformance. It was added after the firm-level results were known and is exploratory:

- **Top-N overweight (±5pp):** identify top 3 sectors by CVM score, overweight each by +5pp vs equal-weight baseline; underweight bottom 3 by -5pp each.
- **Equal-weight overlay (±3pp):** apply small CVM-proportional tilts capped at ±3pp per sector.
- **Score-proportional:** weight sectors proportional to their CVM composite score.

Each rule is compared with an equal-weight-sector benchmark. The excess returns are one-year returns measured every quarter, so an ordinary paired t-test overstates significance. The reported p-value is the share of simulated series without any effect, built from independent quarters with the same overlap, whose t-statistic is at least as large (`overlap_test` in `cvm_research/stats.py`). Newey-West errors and tests on separate years are reported alongside.

Growth paths add a quarter of each one-year return per quarter-end, (1 + r)^(1/4). The attribution multiplies each sector’s average overweight by its return relative to the benchmark.

-----

## 5. Validation

The Python scoring engine agrees with the JavaScript implementation on 18 reference cases, within one point per dimension, layer and composite (`tests/test_parity.py`). The cases cover nine of the eleven sectors and five countries. This validates that empirical results are not artifacts of a divergent implementation.

Between May and December 2026 the JavaScript reference file in the repository still held superseded sector baselines for progressive practices, so the published test failed. The file has been refreshed and all 18 cases pass. `scoring.py`, which produced the results, was not affected.

The validation reference cases are published as part of the research code repository.

-----

## 6. Known Limitations

The following limitations are disclosed transparently and discussed in Section 7 of the empirical chapter:

1. **Look-ahead in four dimensions.** D6 and D7 use one current yfinance snapshot per firm, not historical 13F-aggregated data, and the D8 and D9 baselines come from recent sector reports. Both are applied to all past quarters, so past scores contain information from after the observation date. Within-firm variation over time is not captured.
1. **Sector-tier dimensions.** D8 (culture) and D9 (progressive practices) are derived from annual sector aggregates rather than per-firm data. These dimensions contribute sector-correlated signal to the composite. The empirical chapter reports a robustness specification excluding both dimensions.
1. **Geographic scope.** Primary analysis is US-only; global panel is used as robustness. Findings are not directly generalizable to other geographies or time periods.
1. **Regime specificity.** The study window (2016-2025) is dominated by post-GFC bull market conditions with one major crisis period (COVID 2020-2021). Findings may not generalize to extended bear markets or pre-2008 regimes.
1. **Survivorship bias.** Universe is constructed from current S&P 500 / Stoxx 600 / Nikkei 225 constituents. Firms that were delisted or acquired during the study period are not included. This is a known bias in cross-sectional asset-pricing studies and is acknowledged but not corrected here.
1. **Transaction costs and frictions.** Sector portfolio backtest does not model transaction costs, taxes, or market-impact frictions. Realized live-trading returns would be lower than reported backtest returns.
1. **Overlapping returns.** One-year returns measured every quarter are not independent observations. The 35 quarter-ends cover about nine separate years, which limits what any test on this sample can establish.
1. **Thin sectors.** Real estate, utilities and materials are represented by one US company each, energy by three.
1. **Statistical power on Q4.** The empirical Q4 quartile contains only five observations in the US-only sample, limiting power for Q1-vs-Q4 quartile comparisons. The above-median binary specification is included as a more statistically powerful alternative.

-----

## 7. Reproducibility

All code is published in a public GitHub repository (FelixDLanger/CVM-Research). Raw data downloads from SimFin are cached locally; the cached data is available on request. The empirical chapter’s tables and figures can be reproduced by running the three notebooks in sequence (01_simfin_pipeline → 02_pca_analysis → 03_backtest_regression). Random seed is fixed at 42 throughout for any stochastic operations.
