# Concentric Value Model — Empirical Findings

**Document version:** 1.2 (2026-12-24), corrects version 1.0 (2026-05-31)

-----

## Correction Notice (December 24, 2026)

Version 1.0 overstated the evidence. The averages, the coefficients of the composite and the sector returns are unchanged. What changes is how much they prove. Version 1.2 adds the figures of a complete re-run on the archived panel: it confirms the corrections and moves a few smaller numbers (last row).

|Version 1.0 said|What was wrong|Corrected|
|---|---|---|
|The benchmark grew to 320x its starting value and Top-N to 400x (Section 2.2)|The code compounded the full one-year return at every quarter-end, so every year counted four times|4.2x and 4.5x over 8.75 years, or 17.9% and 18.7% a year|
|All three allocation rules beat the benchmark significantly, p = 0.014, 0.044 and 0.089 (Section 2.2)|The t-test treated 35 overlapping one-year returns as 35 independent observations; neighboring ones share three of their four quarters|p of about 0.23, 0.33 and 0.41; none is significant|
|Q1 firms beat Q4 firms by 26.1pp in the COVID era, p = 0.027, "robust to all controls" (Section 4)|Q4 holds five firm-quarters in the entire US sample, four of them in this window; the window has eight overlapping quarters|An observation without a reliable test|
|CONS_D is Consumer Discretionary (Section 5.2)|In this study CONS_D is Consumer Defensive; the firms named in the explanation belong to CONS_C|Explanation withdrawn|
|Attribution by sector (Section 2.3)|Overweights were multiplied by the full sector return instead of the return relative to the benchmark; the total was right, the split was not|Technology: 0.67 of the 0.71pp|
|Smaller figures in Sections 1 and 3|They differed slightly from the archived panel|Q1 against Q4: -6.18pp, not -5.94pp; five PCA loadings and two variance shares move by 0.1 points; financial metrics has the second-highest within-sector spread, not the highest|

The corrected p-values come from a simulation: how often does a series without any effect, but with the same overlap, produce a t-statistic at least this large? The test is in `cvm_research/stats.py` (`overlap_test`) and is checked by `tests/test_overlap.py`. Notebook 03 prints it next to Newey-West errors and tests on separate years. The firm-level p-values in Section 3 are now given twice: clustered by quarter-end, as in version 1.0, and with Driscoll-Kraay standard errors, which also allow for the overlap. The three windows in Section 4 are too short for such a correction, so their p-values are too small.

-----

## Executive Summary

This study tests the empirical predictive power of the Concentric Value Model (CVM) at three levels of analysis. None of them shows a statistically reliable signal:

1. **Sector level: ahead on average, not significant.** Three sector-allocation rules derived from CVM scores returned 0.25 to 0.85 percentage points a year more than an equal-weight sector benchmark. Allowing for overlapping returns, the p-values are about 0.23 to 0.41. In the Top-N rule, the overweight in Technology accounts for nearly all of the difference.
1. **Firm level: no reliable signal.** Across the pooled 2016-2025 period, CVM quartile rankings do not produce statistically significant differential returns after controlling for sector, size, beta, and regime.
1. **Crisis period: an observation, not a finding.** In 2020-2021, Q1 firms returned 26.1 percentage points more than Q4 firms, but the comparison rests on a handful of Q4 observations and eight overlapping quarters.

Together, these results support CVM as a structured way to describe and compare company quality. They do not support it as a predictor of returns.

-----

## 1. Factor Structure (PCA on the 10-Dimension Panel)

Before turning to predictive analyses, we examine the underlying factor structure of the 10 CVM dimensions to understand which dimensions covary and how much of the framework’s variance reduces to a smaller set of underlying axes.

### 1.1 Variance Explained

Principal Component Analysis on the standardized US-only panel (~4,000 firm-quarters × 10 dimensions) yields:

- **PC1: 38.9% of variance**
- **PC2: 14.7% of variance**
- **PC3: 11.3% of variance**
- **Cumulative PC1-PC3: 64.8% of variance**
- **Cumulative PC1-PC5: 82.1% of variance**

The first principal component captures over a third of total dimensional variance, and the first three components together explain nearly two-thirds. This indicates that the 10 dimensions are not orthogonal but share substantial common structure — a finding consistent with multi-dimensional quality frameworks generally, where dimensions like financial metrics, tech adoption, and management stake naturally covary at the firm level.

### 1.2 PC1 Composition: Sector-Quality Identity

PC1 loadings (normalized absolute values, in percentage terms) reveal that the dominant component is heavily weighted on dimensions with sector-tier baselines and sector-correlated firm signal:

|Dimension                |Proposed Weight|Empirical PC1 Loading (US-only)|
|-------------------------|---------------|-------------------------------|
|Ownership structure      |12.5%          |10.4%                          |
|Management stake         |12.5%          |11.5%                          |
|Strategic transformation |11.0%          |8.1%                           |
|**Tech adoption**        |11.0%          |**15.9%**                      |
|Financial metrics        |10.0%          |**0.1%**                       |
|Macro environment        |10.0%          |5.8%                           |
|Financial engineering    |10.0%          |5.6%                           |
|**Culture purpose**      |9.0%           |**15.6%**                      |
|**Progressive practices**|9.0%           |**15.2%**                      |
|Market dynamics          |5.0%           |11.7%                          |

Two findings are notable:

**Finding 1: Financial metrics loads at only 0.1% on PC1.** This is the study’s most distinctive empirical observation. Financial metrics has the second-highest within-sector standard deviation (17.02; only strategic transformation is higher, at 23.86, and the other eight lie below 10), meaning it varies enormously firm-to-firm even within the same sector. PCA standardizes columns before extracting components, so dimensions with high within-sector variation get their variance distributed across multiple PCs rather than concentrated in PC1. The interpretation is not that financial metrics are unimportant — they are, in fact, one of the two most firm-specific dimensions. Rather, financial metrics measure a different axis of quality than what PC1 captures. PC1 is essentially sector-quality identity; financial metrics is firm-specific quality.

**Finding 2: Culture purpose (15.6%) and progressive practices (15.2%) load disproportionately on PC1.** Both dimensions are derived from sector-tier baselines (see methodology), meaning their values are nearly constant within a sector (standard deviations of 0.74 and 0.83). They contribute almost no within-sector variance and therefore behave as sector-identity proxies. Their elevated PC1 loadings confirm that PC1 is dominated by sector identity rather than per-firm quality differentials.

### 1.3 Global vs US-Only PCA Comparison

The US-only PCA loadings shift in expected directions versus the global panel:

- Ownership structure rises from 8.5% (global) to 10.4% (US-only), reflecting the per-firm enrichment for US firms via yfinance ownership snapshots.
- Tech adoption rises from 14.8% to 15.9%, indicating cleaner sector identification with uniform US data quality.
- Other dimensions remain relatively stable, with the persistent low loading on financial metrics confirming this is not a global-data artifact but a real structural finding.

### 1.4 Implications

The PCA results inform interpretation of the subsequent predictive analyses in several ways:

1. **PC1 = sector-quality identity.** Predictive results that depend heavily on PC1 are partly measuring sector identity rather than firm-specific quality. This is consistent with what we observe in Audits 1-5 of the regression analysis (Section 3.1).
1. **Financial metrics is a separate quality axis.** The framework’s broad composite mixes sector-quality (PC1) with firm-specific quality (PC2-PC3 territory, where financial metrics likely concentrates). Future research could decompose the composite into these axes explicitly.
1. **The framework has coherent factor structure.** Despite the dimensional heterogeneity, the panel reduces to ~3 meaningful axes explaining 65% of variance. This is the structural validation for treating the composite as a meaningful aggregate rather than a noisy assortment of unrelated dimensions.

-----

## 2. Sector-Level Findings (Primary)

### 2.1 Sector-CVM Score and Sector Forward Return

Mean sector composite scores and mean sector 1-year forward returns over the 35 quarterly start dates of the US-only sample (the last is March 31, 2025; each return runs one year beyond its start date):

|Sector|Mean CVM Composite|Mean 1-Yr Forward Return|
|------|------------------|------------------------|
|TECH  |72.30             |32.06%                  |
|COMM  |65.37             |17.87%                  |
|HC    |65.19             |14.61%                  |
|CONS_D|64.85             |13.90%                  |
|FIN   |60.20             |21.08%                  |
|INDUS |59.91             |19.96%                  |
|CONS_C|59.00             |24.10%                  |
|RE    |58.11             |14.49%                  |
|UTIL  |57.77             |14.81%                  |
|MAT   |54.08             |18.06%                  |
|ENERGY|53.26             |14.34%                  |

CONS_C is Consumer Cyclical and CONS_D Consumer Defensive. RE, UTIL and MAT are represented by one company each, ENERGY by three.

The Pearson correlation between sector CVM composite and sector forward return is **+0.519 (p=0.102, n=11 sectors)**, and the OLS slope is +0.52 percentage points of annual forward return per 1-point increase in mean sector composite. The correlation is not significant and rests on one sector: without Technology it is -0.05 (p=0.88). The clearest outlier is CONS_D, which the framework rates highly but which had the lowest return in the sample (Section 5.2).

### 2.2 Portfolio Backtest: Ahead on Average, Not Significant

Three CVM-derived sector-allocation rules are compared with an equal-weight-sector benchmark at 35 quarterly start dates:

|Rule                  |Mean Return|Excess vs Benchmark|t-statistic|p, ordinary t-test (v1.0)|p, allowing for overlap|
|----------------------|-----------|-------------------|-----------|-------------------------|-----------------------|
|Equal-weight benchmark|18.66%     |—                  |—          |—                        |—                      |
|Top-N (±5pp)          |19.51%     |+0.85pp            |+1.75      |0.089                    |**0.41**               |
|Equal-overlay (±3pp)  |19.17%     |+0.51pp            |+2.59      |0.014                    |**0.23**               |
|Score-proportional    |18.91%     |+0.25pp            |+2.09      |0.044                    |**0.33**               |

All three rules were ahead of the benchmark on average, but the difference cannot be told apart from chance. Each observation is a one-year return, measured every quarter, so neighboring observations share three of their four quarters and the 35 observations cover about nine separate years. The ordinary t-test ignores this. In a simulation with the same overlap and no effect at all, it still reports p < 0.05 in 34% of samples, and t-statistics as large as the three above appear in 41%, 23% and 33% of them.

The three rules use the same scores and the same returns. Their agreement shows that the result does not depend on how the tilt is built. It is not independent confirmation.

Over the 8.75 years covered by the 35 start dates, the equal-weight benchmark grew to 4.2x its starting value (17.9% a year) and the Top-N portfolio to 4.5x (18.7% a year), a 5.7% higher terminal value. The level is flattered by the universe, which consists of companies that are among the largest today.

### 2.3 Sector Attribution

Decomposing the Top-N portfolio’s excess return on sample averages. A sector contributes its average overweight times its return relative to the benchmark (18.66%):

|Sector        |Avg Overweight|Avg Sector Return|Relative to Benchmark|Contribution  |
|--------------|--------------|-----------------|---------------------|--------------|
|TECH          |+5.00pp       |32.06%           |+13.40pp             |**+0.67pp**   |
|ENERGY        |-5.00pp       |14.34%           |-4.32pp              |+0.22pp       |
|RE            |-2.57pp       |14.49%           |-4.17pp              |+0.11pp       |
|UTIL          |-2.00pp       |14.81%           |-3.85pp              |+0.08pp       |
|MAT           |-3.29pp       |18.06%           |-0.60pp              |+0.02pp       |
|FIN           |-0.29pp       |21.08%           |+2.42pp              |-0.01pp       |
|INDUS         |-0.57pp       |19.96%           |+1.30pp              |-0.01pp       |
|COMM          |+2.86pp       |17.87%           |-0.79pp              |-0.02pp       |
|CONS_C        |-0.86pp       |24.10%           |+5.44pp              |-0.05pp       |
|CONS_D        |+3.00pp       |13.90%           |-4.76pp              |-0.14pp       |
|HC            |+3.71pp       |14.61%           |-4.05pp              |-0.15pp       |
|**Net excess**|              |                 |                     |**+0.71pp/yr**|

**Attribution finding:** Technology accounts for 0.67 of the 0.71 percentage points. The other ten calls add up to +0.04pp: the underweights in ENERGY, RE and UTIL added 0.40pp, and the remaining calls, above all the overweights in HC and CONS_D, took nearly all of it back. The calls on FIN, INDUS, and CONS_C were *wrong* directionally: these sectors beat the benchmark, and the framework’s score did not anticipate it.

The excess here is 0.71pp rather than the 0.85pp of Section 2.2 because a decomposition on sample averages leaves out how weights and returns move together over time (0.14pp).

This attribution is consistent with a “concentrated bet on Tech being a high-quality sector during a tech-favorable decade” interpretation. Beyond that one call, the sector ranking shows no relation to returns in this sample.

-----

## 3. Firm-Level Findings — Pooled Sample

Each table shows two p-values. The first clusters by quarter-end, as in version 1.0. The second uses Driscoll-Kraay standard errors with three lags, which also allow for the overlap of one-year returns. The second is the one to rely on; the coefficients are the same.

### 3.1 Continuous Composite Regression

The primary specification regresses 1-year forward returns on composite score with full controls:

|Sample                        |Composite Coefficient|p, clustered (v1.0)|p, allowing for overlap|
|------------------------------|---------------------|-------------------|-----------------------|
|Global (200 firms, 3,668 obs) |-0.41                |0.040              |**0.15**               |
|US-only (100 firms, 3,260 obs)|-0.34                |0.093              |**0.26**               |

The composite coefficient is *negative* in both samples. Read literally: a 1-point increase in composite score is associated with 0.34-0.41 percentage points *lower* annual forward return, controlling for sector, size, beta, and regime. Allowing for the overlap, neither coefficient is reliably different from zero. The global panel is not an independent check either: 3,260 of its 3,668 observations (89%) are the US sample.

This finding requires careful interpretation. Three readings are defensible:

1. **Mean reversion at the high end.** Highest-composite firms may have already run up by their measurement date, with forward returns mean-reverting lower.
1. **Efficient markets pricing.** Publicly observable quality characteristics are already priced into market valuations; firms scoring high on observable quality earn risk-adjusted returns equal to or slightly below the market average.
1. **The composite is partially measuring sector identity.** Robustness check Audit 5 confirms that the composite’s predictive power drops to near zero when sector fixed effects are removed (coefficient flips from -0.34 to +0.03, p=0.72 allowing for overlap). This indicates that within-sector firm-level signal is approximately null, and the marginal negative coefficient with sector FE reflects a small within-sector mean-reversion effect.

### 3.2 Quartile Dummy Regression — US-Only

Quartile coefficients relative to Q4 (lowest CVM composite) in the US-only sample:

|Quartile    |Coefficient vs Q4|p, clustered|p, allowing for overlap|
|------------|-----------------|------------|-----------------------|
|Q1 (highest)|-6.18pp          |0.62        |0.52                   |
|Q2          |+3.52pp          |0.78        |0.71                   |
|Q3          |+1.38pp          |0.91        |0.89                   |

None are statistically significant. The Q4 reference contains only five observations in the US-only sample (Exxon Mobil twice, Chevron, Booking Holdings and NextEra Energy), limiting statistical power and inflating standard errors. The quartile coefficients should be interpreted as informative about the *absence* of a strong firm-selection signal rather than as precise effect estimates.

### 3.3 Refinement Tests

Three alternative bucket specifications were tested to address quartile imbalance and sector-tier baseline contamination:

|Test                                         |Effect            |p, clustered (v1.0)|p, allowing for overlap|Conclusion     |
|---------------------------------------------|------------------|-------------------|-----------------------|---------------|
|Above-median vs below-median (Q1+Q2 vs Q3+Q4)|+1.94pp           |0.34               |0.35                   |Not significant|
|Tercile T1 vs T3                             |-2.35pp           |0.47               |0.64                   |Not significant|
|Composite excluding D8+D9                    |-0.33 (continuous)|0.052              |0.19                   |Not significant|

Without D8 and D9 the coefficient is nearly the same as for the full composite. Version 1.0 called this specification marginally significant (p = 0.052). Allowing for the overlap, it is not.

-----

## 4. Firm-Level Findings — Sub-Period Decomposition

The quartile dummy regression re-estimated within each of three regimes. The windows are too short for a correction, so these p-values do not allow for overlap:

|Period                |Q1 vs Reference|p, clustered|Quarter-ends|Reference group          |
|----------------------|---------------|------------|------------|-------------------------|
|Pre-COVID (2016-2019) |-7.99pp        |0.18        |14          |Q3 (134 observations)    |
|COVID era (2020-2021) |+26.10pp       |0.027       |8           |Q4 (**4** observations)  |
|Inflation+ (2022-2025)|-6.30pp        |0.53        |13          |Q4 (**1** observation)   |

Before COVID, no US observation falls into Q4, so the comparison group there is Q3.

**The COVID-era number is the largest in the study and the least reliable.** During the COVID crisis and recovery, high-CVM US firms returned 26.1 percentage points more over one year than the comparison group. Three things keep this from being a finding:

- **The comparison group is tiny.** The reference is Q4, which holds four firm-quarters in this window: two of Exxon Mobil and one each of Chevron and Booking Holdings. The coefficient compares a broad group with three companies.
- **The window is short.** Eight quarter-ends of overlapping one-year returns cover about two to three separate years.
- **The p-value is too small.** It uses the normal distribution. With eight clusters, a t-distribution with seven degrees of freedom gives 0.062, before any allowance for overlap.

The direction fits the literature on flight to quality, in which firms with strong fundamentals hold up better under stress. This sample cannot confirm it for CVM. The balanced comparisons in Section 3.3, on the pooled sample, show no difference.

The pre-COVID and post-2022 sub-periods produce point estimates that are negative and not statistically significant.

-----

## 5. Discussion

### 5.1 What the Results Support

- **Sector level:** the tilts were ahead of the benchmark on average, by a margin that chance can explain. In the Top-N rule, almost all of it comes from Technology.
- **Firm level (pooled):** within-sector firm-quality differentials are approximately efficiently priced. The framework does not produce significant firm-selection alpha.
- **Firm level (crisis):** the point estimate is large and points in the expected direction, but the sample cannot test it.

The firm-level null fits efficient pricing of publicly observable quality. The crisis estimate would fit the regime-dependent quality factor of Asness, Frazzini and Pedersen (2019) if a larger sample confirmed it.

### 5.2 The Consumer Defensive Outlier

CONS_D is the most striking outlier in the sector-level analysis: high CVM composite (64.85, 4th highest) but lowest realized sector return (13.90%). In this study CONS_D stands for Consumer Defensive: Walmart, Procter & Gamble, Costco, Coca-Cola, PepsiCo, Philip Morris International and Altria. The framework rates the sector highly for its financial metrics, financial engineering and macro environment, where its baselines are the highest of all sectors. Steady sectors tend to lag in a strong market, and the benchmark returned 18.66% a year.

This highlights a real limitation of structural scoring for forward-return prediction: quality describes a company, not the return its price still offers.

*Version 1.0 read the label as Consumer Discretionary and explained the low return with NKE, MCD, SBUX, HD and LOW. Those firms belong to CONS_C (Consumer Cyclical), which returned 24.10%, the second-highest of all sectors.*

### 5.3 The Negative Composite Coefficient

The negative coefficient on continuous composite (p=0.15 global, p=0.26 US-only, allowing for overlap) is the most counterintuitive result. Three explanations were considered:

1. Mean reversion at high composite valuations
1. Efficient pricing of observable quality
1. Sector-correlation absorption

The robustness check excluding sector FE (Audit 5) supports interpretation 3: composite-without-sector-FE has coefficient +0.03 (p=0.72), suggesting that sector identity absorbs nearly all of the composite’s apparent signal. Within sectors, the small negative coefficient likely reflects mild mean-reversion at the high end. Since the coefficient is not reliably different from zero, it should not be read as a contrarian signal.

### 5.4 Implications for Framework Positioning

The results support using CVM as a **structured way to assess company quality**, not as a forecasting tool:

- **For sector allocation:** no reliable signal. The tilts were ahead by 0.25 to 0.85 percentage points a year, statistically indistinguishable from zero and, in the Top-N rule, driven by one sector.
- **For crisis-period stock selection:** a hypothesis worth testing on more than one crisis, not a result.
- **For normal-period stock selection:** the framework does not produce significant outperformance; within-sector quality is approximately priced in.

This matches how practitioners typically use quality frameworks: as one input among several that makes a judgment explicit and comparable.

-----

## 6. Limitations and Generalizability

The findings are subject to the limitations enumerated in the methodology section. The most consequential for interpretation:

- **Overlapping returns.** One-year returns measured every quarter overlap. The p-values for the sector rules come from a simulation, those for the pooled regressions from Driscoll-Kraay standard errors. The three windows of Section 4 cannot be corrected in this way.
- **Exploratory sector test.** The sector backtest was added after the firm-level results were known. It was not specified in advance.
- **Thin sectors.** RE, UTIL and MAT are one company each and ENERGY three, so four of the eleven “sectors” are single-company or near-single-company returns.
- **Survivorship.** The universe consists of current index members, which lifts average returns across the whole panel.
- **Layer weights.** The study was run with weights of 22% for corporate positioning and 18% for the organizational core. The paper and the public tool use 25% and 15%. The difference moves the composite by 0.2 points on average and 1.3 at most, and the sector rules and the composite regression lead to the same conclusions with either set.
- **Dividend-adjusted valuation inputs.** Market capitalization, P/E and P/B use the dividend-adjusted price, which understates past values for firms that have paid dividends since.
- **Geographic scope.** Primary findings are US-only. Generalization to other geographies, particularly emerging market Asia where the author’s research interest is concentrated, requires separate empirical validation.
- **Regime specificity.** The 2016-2025 window includes one major crisis (COVID) and is dominated by a tech-favorable bull market regime. The averages may not generalize to extended periods of tech underperformance.
- **Look-ahead in four dimensions.** D6 and D7 use one current ownership snapshot per firm, held constant over the whole period, and the D8 and D9 sector baselines come from recent sector reports. Past scores therefore contain information from after the observation date. Changes in ownership over time are not captured.
- **Sector-tier sector-correlation.** D8 and D9 introduce sector-correlated signal into the composite. The robustness check excluding these dimensions gives nearly the same coefficient.
- **No transaction-cost modeling.** The sector backtest does not account for transaction costs, taxes, or market-impact frictions. Realized portfolio returns would be lower in live implementation.

-----

-----

## 7. Future Research

This study leaves substantial empirical territory open for follow-up work. We identify five priority directions, ordered by feasibility:

### 7.1 Geographic Generalization

The primary analysis is US-only. The global 200-firm robustness check uses sector-baseline scoring for non-US firms on D6 and D7, limiting interpretation. A natural extension is replication on a paid-data European panel (Refinitiv or Bloomberg coverage of Stoxx 600 or FTSE 350) and an APAC panel (TSE Prime, KOSPI 200, HSI), with per-firm ownership and ESG data of comparable quality to the US sub-sample. This would test whether there is a sector-allocation signal outside the US tech-favorable regime that dominated 2016-2025.

### 7.2 Extended Time Horizon

The 9-year study window is dominated by post-GFC bull-market conditions with one major crisis (COVID 2020-2021). A 20-year or 30-year extended panel (2000-2025) would include multiple distinct regimes — the 2000-2002 dot-com bust, the 2008-2009 financial crisis, the 2010-2015 recovery, and the post-2020 inflation period. This would test the crisis-period hypothesis (Section 4) across multiple stress episodes rather than just COVID.

### 7.3 Sub-Sector Granularity

Broad sector-tier baselines give very different businesses the same score. A natural refinement is to use GICS sub-industry (8-digit) rather than sector (4-digit) for D8 and D9 baselines. This would distinguish, for example, “discretionary retail” from “discretionary durables” from “discretionary services,” each with different operational and ESG profiles. Sub-sector granularity would also enable more precise sector-allocation rules.

### 7.4 Composite Weighting Optimization

The current composite weights are theory-driven (Section 3.1 of Methodology) rather than empirically optimized. A follow-up could derive optimal weights from a forward-return prediction objective using cross-validated regularized regression (e.g., elastic net with leave-one-quarter-out cross-validation). The theoretical weights serve as a strong baseline; empirical optimization would test whether they can be materially improved. Critically, such optimization must be conducted out-of-sample to avoid overfitting.

### 7.5 Alternative Dependent Variables

This study uses 1-year forward total return as the dependent variable. Three alternatives are worth investigating:

- **Risk-adjusted returns** (Sharpe ratio, Sortino ratio) to test whether the framework captures risk-adjusted quality rather than absolute return.
- **Drawdown-conditional returns** to test the flight-to-quality hypothesis more directly than the crisis-period subsample.
- **Multi-horizon returns** (3-year, 5-year) to test whether the framework’s signal manifests at longer horizons where mean-reversion noise dampens.

### 7.6 Time-Series Ownership Data

The current implementation uses one current yfinance snapshot per firm for D6 and D7 (institutional and insider ownership). True historical 13F-aggregated institutional ownership requires multi-day fan-out across thousands of filer-level filings per quarter. Implementing this — likely via a paid Bloomberg or Refinitiv API — would enable within-firm time-series variation in ownership to be detected. This may meaningfully strengthen firm-level predictive findings, particularly in periods where ownership changes are themselves diagnostic (e.g., institutional accumulation preceding price appreciation).

### 7.7 Out-of-Sample 2026 Validation

The study window ends 2025-Q4. As 2026 data accumulates, an out-of-sample test of the v2.5 framework on 2026-2027 forward returns would provide the cleanest test of whether the framework carries any signal. We commit to publishing an annual update of the sector-allocation backtest as new data becomes available.

### 7.8 Regime-Dependent Sector Baselines

The CVM framework as currently calibrated captures regime context partially but incompletely. The macro_environment dimension (D10) includes country-level adjustments (e.g., -8pp for Turkey, -5pp for emerging markets) and a per-firm macro overlay responsive to inflation, GDP growth, and policy rates. These mechanisms detect macroeconomic stress at the firm level.

However, the framework’s sector baselines for D8 (culture purpose), D9 (progressive practices), and the sector component of D10 (macro environment) are **static across regimes**. They reflect structural sector quality under prevailing conditions but do not adjust when the macro environment shifts. The 2016-2025 calibration implicitly encodes a disinflationary, tech-favorable, ESG-positive regime: TECH receives a high D9 baseline (78) partly because the Sustainalytics 2024 industry reports score it favorably; ENERGY receives a low D9 baseline (38) for the inverse reason.

If the macroeconomic regime shifts to stagflation, reflation, or a commodity-favorable cycle, sectors with currently low CVM baselines (energy, materials, defense-exposed industrials) may earn forward returns disproportionate to their static framework scores. The allocation rules (Section 2) would systematically underweight precisely the sectors that outperform in a regime change.

A natural extension is **regime-conditional sector baselines** that adjust D8, D9, and the sector-component of D10 based on detected macro regime. Methodologically, this requires:

1. A regime classifier — typically 3-5 regimes based on inflation, growth, and rate-cycle stages.
1. Regime-specific sector-baseline matrices, calibrated to historical sector returns within each regime.
1. A regime-detection update cadence (quarterly or monthly).

This extension would address a real limitation of the current framework: regime-blindness. It would also significantly extend the framework’s intellectual contribution, positioning CVM as a regime-aware quality framework rather than a regime-specific one. We treat this as a substantial follow-up research direction, beyond the scope of the present paper.

-----

## 8. Conclusion

Across 35 quarterly start dates, the Concentric Value Model shows no statistically reliable predictive signal at sector or firm level. Its sector tilts were ahead of an equal-weight benchmark on average, but by a margin that chance can explain and that, in the Top-N rule, one sector accounts for: Technology. Firm-level quartiles do not separate future winners from losers, consistent with efficient-market pricing of publicly observable quality characteristics. The large crisis-period difference rests on too few observations to count as evidence.

The framework’s practical value is in making an assessment of company quality explicit, structured and comparable. Whether it also anticipates returns is an open question that needs a longer sample, more firms per sector and a test specified in advance.
