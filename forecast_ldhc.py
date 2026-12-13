"""
Simple, honest forecast of each ICB's year-end (March 2027) health check coverage.

Method (a baseline, on purpose):
  1. Last year, England coverage went from September 2025 to March 2026 by a ratio R
     (March coverage / September coverage). R shows how much the second half of the
     financial year adds, including any January-March surge.
  2. Forecast for each ICB: March 2027 = September 2026 coverage x R.
  3. Uncertainty band: R differs between ICBs. For ICBs whose code did not change in
     April 2026, work out each ICB's own R. The 10th and 90th percentiles of those
     ratios give a low and a high forecast.

Limits: one year of history only; ICB boundaries changed in April 2026, so the band
uses the unchanged ICBs only; assumes 2026-27 follows last year's seasonal shape.

Usage (from the ld-health-data folder):
    python forecast_ldhc.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from load_clean_ldhc import load, to_wide, icb_summary

F = "learning-disabilities-health-check-scheme-eng-{}.csv"
OUT = Path("output")


def icb_month(month):
    s = icb_summary(to_wide(load([F.format(month)])))
    eng = 100 * s["checks_14plus"].sum() / s["register_14plus"].sum()
    return s.set_index("ICB_CODE"), eng


def main():
    OUT.mkdir(exist_ok=True)
    sep25, eng_sep25 = icb_month("Sep-2025")
    mar26, eng_mar26 = icb_month("Mar-2026")
    sep26, eng_sep26 = icb_month("Sep-2026")

    print(f"England coverage: Sep 2025 {eng_sep25:.1f}% | Mar 2026 {eng_mar26:.1f}% | Sep 2026 {eng_sep26:.1f}%")
    R = eng_mar26 / eng_sep25
    print(f"England Sep->Mar ratio last year (R): {R:.2f}")

    # ICB-level ratios, only for ICBs present in all three months (unchanged codes)
    same = sep25.index.intersection(mar26.index).intersection(sep26.index)
    ratios = mar26.loc[same, "coverage_pct"] / sep25.loc[same, "coverage_pct"]
    lo_r, hi_r = ratios.quantile(0.10), ratios.quantile(0.90)
    print(f"ICBs with unchanged codes: {len(same)} of {len(sep26)}")
    print(f"ICB ratios: 10th percentile {lo_r:.2f}, 90th percentile {hi_r:.2f}")

    f = sep26[["ICB_NAME", "coverage_pct"]].rename(columns={"coverage_pct": "sep26_pct"})
    f["forecast_mar27_pct"] = (f["sep26_pct"] * R).clip(upper=100)
    f["low_pct"] = (f["sep26_pct"] * lo_r).clip(upper=100)
    f["high_pct"] = (f["sep26_pct"] * hi_r).clip(upper=100)
    f["code_unchanged"] = f.index.isin(same)
    f = f.sort_values("forecast_mar27_pct", ascending=False).round(1)
    f.to_csv(OUT / "icb_forecast_mar2027.csv")

    eng_fc = min(eng_sep26 * R, 100)
    print(f"\nEngland forecast, March 2027: {eng_fc:.1f}% "
          f"(band {eng_sep26 * lo_r:.1f}% to {min(eng_sep26 * hi_r, 100):.1f}%) vs last year {eng_mar26:.1f}%")
    print("\nBottom 5 ICBs by forecast:")
    print(f.tail(5)[["ICB_NAME", "sep26_pct", "forecast_mar27_pct", "low_pct", "high_pct"]].to_string())

    # Chart: forecast with band, one row per ICB
    s = f.sort_values("forecast_mar27_pct")
    names = s["ICB_NAME"].str.replace("NHS ", "", regex=False).str.replace(" Integrated Care Board", "", regex=False)
    fig, ax = plt.subplots(figsize=(9, 11))
    y = range(len(s))
    ax.hlines(y, s["low_pct"], s["high_pct"], color="#9fc3ef", lw=4)
    ax.plot(s["forecast_mar27_pct"], y, "o", color="#257de0", ms=5)
    ax.axvline(eng_mar26, color="#666666", lw=1, ls="--")
    ax.text(eng_mar26 + 0.3, len(s) - 0.5, f"Last year {eng_mar26:.1f}%", fontsize=9, va="top", color="#191919")
    ax.set_yticks(list(y))
    ax.set_yticklabels(names, fontsize=8)
    ax.set_xlabel("Forecast % of 14+ register with a health check by March 2027 (dot), 10th-90th percentile band (bar)",
                  fontsize=9, color="#666666")
    ax.set_title("Year-end health check coverage forecast by ICB, March 2027", loc="left", fontsize=12)
    for side in ["top", "right", "left"]:
        ax.spines[side].set_visible(False)
    ax.grid(axis="x", color="#eeeeee")
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(OUT / "icb_forecast_mar2027.png", dpi=150)
    print(f"\nWrote {OUT / 'icb_forecast_mar2027.csv'} and {OUT / 'icb_forecast_mar2027.png'}")


if __name__ == "__main__":
    main()
