# cvm-research

**Empirical validation of the Concentric Value Model**

Companion research repository to [`Concentric_Value_Model`](https://github.com/FelixDLanger/Concentric_Value_Model). Contains doctoral-research code that empirically tests the framework against 10 years of historical fundamentals.

> **Correction, December 24, 2026.** Version 1.0 of the findings overstated two results. The benchmark grew to about 4.2x its starting value over the sample, not 320x. And the excess returns of the three sector-allocation rules are not statistically significant once overlapping one-year returns are taken into account (p of about 0.23, 0.33 and 0.41 instead of 0.014, 0.044 and 0.089). Details: [Correction Notice](Findings/CVM%20Findings.md#correction-notice-december-24-2026).

## Findings in brief

- **Sector tilts** were ahead of an equal-weight benchmark by 0.25 to 0.85 percentage points a year. The difference is not significant. In the Top-N rule, the one broken down by sector, almost all of it comes from Technology.
- **Individual stocks:** the score does not separate future winners from losers.
- **Crisis period (2020-2021):** a large difference in the expected direction, on too few observations to count as evidence.

The framework structures a judgment about company quality. The study gives no reliable evidence that it predicts returns. Full text: [`Findings/`](Findings).

## Research questions

- **Q-A:** Do CVM top-quartile firms deliver higher risk-adjusted forward returns than bottom-quartile firms over 2016–2025, after controlling for sector, country, size, beta, and regime?
- **Q-B:** Are the proposed CVM layer weights consistent with the empirical principal components of firm-level scores across a 200-firm sample over 2016–2025?

## Methodology — what makes this work defensible

**Point-in-time fundamentals.** Financial statements enter only once they were published (filtered via SimFin's `publish_date`). Four of the ten dimensions are not point-in-time: insider and institutional ownership are one current snapshot per firm, and the sector baselines for culture and progressive practices come from recent sector reports. Both are applied to all past quarters, so past scores contain later information.

**Engine parity.** The Python scoring engine (`cvm_research/scoring.py`) is a port of the public tool's JavaScript engine as it stood when the study was run. `tests/test_parity.py` compares the two on 18 reference cases, within ±1 point per dimension, layer and composite. One difference has arisen since: the tool now weights corporate positioning at 25% and the organizational core at 15%, as the paper does, while the study was run with 22% and 18%. In the study's panel that moves the composite by 0.2 points on average and 1.3 at most, with the same conclusions.

**Proper derivations.** PE, PB, market_cap, and beta are properly computed (price × shares; 252-day trailing regression for beta), not approximated. ROE uses trailing-twelve-month net income, not crude quarterly × 4 annualization.

**All five controls.** Sector fixed effects, country fixed effects, log market cap, market beta, and regime dummies for COVID-2020 + the 2022–2023 inflation/hiking cycle. Zero-variance dummies are explicitly dropped before estimation to avoid silent collinearity failures.

**Standard errors that fit the data.** Clustered by `as_of` quarter for firms that move together, and Driscoll-Kraay or simulation-based tests for one-year returns that overlap from quarter to quarter (`cvm_research/stats.py`, checked by `tests/test_overlap.py`).

**Trading-day calendar.** Forward returns use pandas business-day offsets (BDay × 252), not calendar-day approximations that drift on weekends.

## Sample

200 publicly listed firms (S&P top 100, EuroStoxx + UK top 50, Nikkei top 20, APAC ex-Japan top 30) × 40 quarter-ends (2016-Q1 through 2025-Q4) = up to **8,000 firm-quarter observations**. The regressions use the **3,668** with complete data and a full one-year return, **3,260** of them US firms. The US sample is the primary one.

## Files

```
cvm-research/
├── README.md                          # this file
├── requirements.txt                   # Python dependencies
├── .gitignore                         # excludes data caches
├── notebooks/
│   ├── 01_simfin_pipeline.ipynb       # Point-in-time data assembly + forward returns
│   ├── 02_pca_analysis.ipynb          # Q-B: empirical layer weights + parity verification
│   └── 03_backtest_regression.ipynb   # Q-A: framework alpha, sector backtest, corrected inference
├── cvm_research/                      # shared Python module
│   ├── __init__.py
│   ├── scoring.py                     # Port of the JS scoring engine
│   ├── ownership_enrichment.py        # Insider and institutional ownership snapshots
│   ├── pit_data.py                    # Point-in-time data assembly
│   └── stats.py                       # Panel regressions, tests for overlapping returns
├── Findings/
│   ├── CVM Findings.md                # Results and correction notice
│   └── CVM Methodology.md             # Data, variables, specifications, limitations
├── tests/
│   ├── js_reference.js                # JS scoring engine (Node.js CLI)
│   ├── test_parity.py                 # Python vs JS parity test (18 cases)
│   └── test_overlap.py                # Growth and significance with overlapping returns
└── thesis_appendix/                   # generated tables/charts (gitignored content)
```

## Running on Google Colab

1. Sign in to [colab.research.google.com](https://colab.research.google.com)
2. File → Open notebook → GitHub tab → `FelixDLanger/cvm-research`
3. Add your SimFin API key to Colab Secrets (left sidebar, key icon → name `SIMFIN_API_KEY`)
4. Open `notebooks/01_simfin_pipeline.ipynb` → Runtime → Run all
5. Repeat for notebooks 02 and 03

## Running the tests locally

```bash
cd cvm-research
python tests/test_parity.py     # requires Node.js
python tests/test_overlap.py
```

All 18 parity cases should pass. If any case fails, the Python engine has drifted from the JS reference; do not run empirical analysis until parity is restored.

## Limitations

Honest about what this study does and doesn't address:

- **SimFin coverage.** Data sourced via the SimFin Start tier (10-year bulk history), covering the 2016–2025 window. Coverage is US-strong; EU and APAC coverage varies, so the effective sample for non-US firms may be below nominal. A validation gate in Notebook 01 halts the pipeline if fundamental coverage falls below 50%, preventing silently-degraded panels.

- **Culture dimension (D8).** This dimension uses sector-stratified baseline scoring (TECH 75 / ENERGY 50 / FIN 55 / etc.) informed by published workplace-quality distributions (Glassdoor sector aggregates, Best Places to Work lists). The Python scoring engine *also* accepts per-firm `glassdoorRating` and `glassdoorRecommend` inputs when sourced. The baseline approach is **semi-live evidence-based** — refreshed annually with public sector data — and captures roughly 70% of the signal a per-firm scrape would provide. For DBA-grade rigor a future revision could integrate per-firm Glassdoor data (currently blocked by API partnership requirements).

- **Forward returns.** 1-year horizon. Different horizons (6m, 2y, 3y) may produce different magnitudes; this is a quantitative robustness check worth running but it's not a methodological limitation.

- **PCA is on contemporary scores.** The PCA in notebook 02 pools all firm-quarter observations and computes loadings on the combined sample. A more sophisticated analysis would examine whether the principal-component structure is stable across sub-periods. The current build is structured to meet the methodological expectations of a DBA viva defence; a richer time-varying analysis is a natural follow-up paper.

- **Sample selection.** The 200-firm reference universe was selected to represent investable mega-cap and large-cap firms across major markets. Results may not generalise to small caps, micro caps, or emerging-market frontier names.

- **Survivorship bias.** The 200-firm universe consists of today's large companies, so firms that were delisted or acquired during the study are not included. This lifts average returns across the whole panel. A survivorship-free study would have to build the universe at each quarter-end from the index membership of that date.

- **Overlapping returns and thin sectors.** The 35 quarter-ends with a full one-year return cover about nine separate years. Real estate, utilities and materials are one US company each.

## Data sources

- **Fundamentals:** [SimFin](https://simfin.com) — accessed through a paid Start tier subscription. Bulk CSVs are not redistributed in this repository.
- **Ownership snapshots (US firms):** Yahoo Finance, through the `yfinance` library.
- **Country macro:** [World Bank Open Data](https://data.worldbank.org) — public API, no key required.
- **Sector reference baselines:** internal to the CVM framework; see `index.html` in the public tool repo for source.

## Citing this work

> Langer, F. D. (2026). *The Concentric Value Model - A Modern Framework for Evaluating Public Companies and Stock Price Performance for Contemporary Capital Markets.* SSRN working paper. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6846940

## Status

- **Public tool:** [live](https://felixdlanger.github.io/Concentric_Value_Model/), source at [Concentric_Value_Model](https://github.com/FelixDLanger/Concentric_Value_Model)
- **This repository:** public. The results of May 2026 are corrected as described above. A complete re-run of notebook 03 on the archived panel (December 24, 2026) confirms the corrections. The findings (version 1.2) give the p-values that allow for the overlap: from a simulation for the sector rules, with Driscoll-Kraay errors for the regressions.

## Disclaimer

This is academic research code structured to meet the methodological expectations of a DBA viva defence. The historical analyses are intended as empirical validation of a methodology, not as investment recommendations. Past performance does not predict future returns. See the public tool's footer for full terms.

## Changelog

**v2.6.0 (December 24, 2026) — corrections**
- **Growth paths:** each quarter-end now adds a quarter of its one-year return, (1 + r)^(1/4). Before, the full one-year return was compounded every quarter.
- **Significance of the sector rules:** `overlap_test` allows for overlapping one-year returns; notebook 03 reports it next to the ordinary t-test.
- **Regressions:** optional Driscoll-Kraay errors (`cov="driscoll-kraay"`). Controls without variation are now dropped in every run, not only in verbose ones.
- **Smaller fixes in notebook 03:** Sharpe ratio and spread no longer annualize one-year returns a second time; the information ratio uses the volatility of the excess return; the attribution uses returns relative to the benchmark; the size of each comparison group is printed.
- **Parity test:** the JavaScript reference held superseded baselines for progressive practices and failed 17 of 18 cases. Refreshed; all 18 pass.
- **Documents:** findings and methodology corrected (version 1.1), and this README. Version 1.2 adds the figures of a complete re-run on the archived panel.

**v2.5 (May 2026)** — study version: US-only analysis as primary sample, robustness audits, sector backtest

**v2.1 (audit fixes)**
- **Phase 1 reconciliation:** the public tool's `index.html` had a latent bug where `sec.id === 'X'` evaluated to `undefined` (the `SECTOR_BASELINES` entries have no `id` field), so sector-conditional anchors in `computeDimensions` silently fell through to defaults. Phase 1 build `2026-05-11.r` corrects this — anchors now reference `stock.sector` directly. Phase 2 Python and Phase 1 production JS now agree across all 18 parity test cases.
- **Banks + insurance schema (audit item #2):** Notebook 01 now loads SimFin's specialized statement schemas for financial-sector firms (`load_income_banks`, `load_income_insurance`, etc.). Without this, ~41 FIN-sector tickers (20% of the universe) silently fell back to baseline scoring.
- **Forward-return horizon validation (audit item #3):** `forward_total_return` now returns None when the target end-date is unreachable in the price data, eliminating late-sample partial-horizon bias.
- **Strict TTM (audit item #4):** `trailing_twelve_month_net_income` now requires all 4 quarters available. Previously accepted 3-quarter sums, biasing PE estimates upward by ~33% for affected firms.
- **Market-proxy availability check (audit item #5):** Notebook 01 explicitly verifies SPY is available before using it as the market index for beta computation. Falls back to equal-weighted universe return if not. Provenance recorded in `panel_metadata.json`.

**v2.0 (initial rigorous rebuild)** — see commit history.
