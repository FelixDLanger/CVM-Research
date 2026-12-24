"""
tests/test_overlap.py — Checks the tools for one-year returns measured every quarter.

Covers the two errors corrected in version 2.6.0 (growth compounded four times,
t-test that ignores the overlap) and the Driscoll-Kraay errors.

Run from repo root:
    python tests/test_overlap.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from cvm_research.stats import _naive_t, growth_path, overlap_test, run_panel_regression  # noqa: E402


def overlapping(rng, rows, n, mean=0.0):
    """`rows` series of n overlapping four-quarter sums of independent quarters."""
    c = np.cumsum(np.hstack([np.zeros((rows, 1)), rng.normal(mean, 1, (rows, n + 3))]), axis=1)
    return c[:, 4:] - c[:, :-4]


def with_t(t, n=35):
    """A series of n values whose ordinary t-statistic is exactly t."""
    x = np.random.default_rng(3).normal(size=n)
    x = (x - x.mean()) / x.std(ddof=1)
    return x + t / np.sqrt(n)


def test_growth_counts_every_year_once():
    # 10% a year over 35 quarter-ends is 1.1 to the power of 8.75 years
    assert np.isclose(growth_path(pd.Series([10.0] * 35)).iloc[-1], 1.1 ** 8.75)


def test_growth_corrects_the_published_figures():
    # version 1.0 compounded every one-year return in full: 319.917 and 399.936
    for wrong, right in ((319.917, 4.23), (399.936, 4.47)):
        r = 100 * (wrong ** (1 / 35) - 1)
        assert np.isclose((1 + r / 100) ** 35, wrong)
        assert round(float(growth_path(pd.Series([r] * 35)).iloc[-1]), 2) == right


def test_p_values_of_the_three_allocation_rules():
    # the t-statistics of the May 2026 run, with and without the overlap
    for t, ordinary, corrected in ((2.59, 0.014, 0.23), (2.09, 0.044, 0.33), (1.75, 0.089, 0.41)):
        o = overlap_test(with_t(t))
        assert abs(o["naive_p"] - ordinary) < 0.001, o["naive_p"]
        assert abs(o["p_overlap"] - corrected) < 0.01, o["p_overlap"]


def test_false_alarms_without_any_effect():
    from scipy import stats as st
    rng = np.random.default_rng(11)
    t = np.abs(_naive_t(overlapping(rng, 20_000, 35)))
    ordinary = np.mean(t > st.t.ppf(0.975, 34))
    critical = np.quantile(np.abs(_naive_t(overlapping(np.random.default_rng(12), 100_000, 35))), 0.95)
    assert 0.32 < ordinary < 0.36, ordinary              # the ordinary test cries wolf a third of the time
    assert 0.045 < np.mean(t > critical) < 0.055         # the corrected one keeps its 5%


def test_a_real_effect_is_still_found():
    o = overlap_test(overlapping(np.random.default_rng(5), 1, 35, mean=1.0)[0])
    assert o["p_overlap"] < 0.01 and len(o["phases"]) == 4 and sum(f["n"] for f in o["phases"]) == 35


def panel(seed=1, firms=40, quarters=35):
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2016-09-30", periods=quarters, freq="QE")
    market = overlapping(rng, 1, quarters)[0]
    rows = []
    for f in range(firms):
        ret, size, beta = overlapping(rng, 1, quarters)[0], rng.normal(26, 1), rng.normal(1, 0.3)
        for t, d in enumerate(dates):
            rows.append((d, "AB"[f % 2], "US", rng.normal(60, 8), float(np.exp(size)), beta, 8 + 5 * market[t] + 6 * ret[t], 0, 0))
    return pd.DataFrame(rows, columns=["as_of", "sector", "country", "composite", "market_cap", "beta",
                                       "forward_return_pct", "covid_regime", "inflation_regime"])


def test_driscoll_kraay_matches_the_formula():
    df = panel()
    fit = run_panel_regression(df, verbose=False, cov="driscoll-kraay")
    X, u = fit.model.exog, fit.resid.to_numpy()
    h = pd.DataFrame(X * u[:, None]).groupby(df["as_of"].to_numpy()).sum().to_numpy()
    S = h.T @ h
    for k in range(1, 4):
        g = h[k:].T @ h[:-k]
        S += (1 - k / 4) * (g + g.T)
    B = np.linalg.inv(X.T @ X)
    ratio = fit.bse.to_numpy() / np.sqrt(np.diag(B @ S @ B))
    assert np.allclose(ratio, ratio[0]) and 0.98 < ratio[0] < 1.04, ratio   # equal up to one small-sample factor


def test_coefficients_do_not_depend_on_the_errors():
    df = panel(2)
    a, b = (run_panel_regression(df, verbose=False, cov=c) for c in ("cluster", "driscoll-kraay"))
    assert np.allclose(a.params, b.params)
    # controls without any variation are dropped, whether or not the run prints
    assert not any("covid" in v or "country" in v for v in a.params.index)


if __name__ == "__main__":
    tests = [(k, f) for k, f in list(globals().items()) if k.startswith("test_")]
    failed = 0
    for name, f in tests:
        try:
            f()
            print(f"  ✓ {name[5:].replace('_', ' ')}")
        except AssertionError as e:
            failed += 1
            print(f"  ✗ {name[5:].replace('_', ' ')}: {e}")
    print(f"\n{len(tests) - failed} passed, {failed} failed")
    sys.exit(1 if failed else 0)
