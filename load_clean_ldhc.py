"""
Load, clean and do a first by-ICB look at the Learning Disabilities Health
Check Scheme (LDHC) monthly CSV from NHS England.

Usage:
    python load_clean_ldhc.py path/to/learning-disabilities-health-check-scheme-eng-<Mon>-<YYYY>.csv [more CSVs...]

Outputs (written to ./output/):
    ldhc_practice_clean.csv   one row per practice per month (wide format)
    ldhc_icb_summary.csv      coverage by ICB per month
    known_issues.md           data quality notes generated from the run
    icb_coverage_<YYYYMM>.png ranked ICB coverage chart for the latest month

Indicator decoding (no data dictionary supplied, so see the notes in the README):
    LD_REG_1417 / LD_REG_18OV  register counts, ages 14-17 and 18+
    LDHCMI034 / LDHCMI035      health checks received, 14-17 / 18+
                               (Numerator = had check, Denominator = eligible,
                                HLTHCHKDEC = chose not to have one)
    LDHCMI036 / LDHCMI037      always <= 034/035; most likely checks WITH a
                               health action plan (unconfirmed, needs the dictionary)
    LDHC021                    monthly payment count (checks done in that month only)
"""
import sys
from pathlib import Path

import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

GEO_COLS = [
    "PRACTICE_CODE", "PRACTICE_NAME", "PCN_ODS_CODE", "PCN_NAME",
    "SUB_ICB_LOC_CODE", "SUB_ICB_LOC_NAME", "ICB_CODE", "ICB_NAME",
    "COMM_REGION_NAME",
]

RENAME = {
    ("LD_REG_1417", "Count"): "reg_14_17",
    ("LD_REG_18OV", "Count"): "reg_18plus",
    ("LDHCMI034", "Numerator"): "checks_14_17",
    ("LDHCMI034", "Denominator"): "eligible_14_17",
    ("LDHCMI034", "HLTHCHKDEC"): "declined_14_17",
    ("LDHCMI035", "Numerator"): "checks_18plus",
    ("LDHCMI035", "Denominator"): "eligible_18plus",
    ("LDHCMI035", "HLTHCHKDEC"): "declined_18plus",
    ("LDHCMI036", "Numerator"): "checks_hap_14_17",
    ("LDHCMI037", "Numerator"): "checks_hap_18plus",
    ("LDHC021", "Count"): "checks_this_month",
}

OUT = Path("output")


def load(paths):
    frames = [pd.read_csv(p, dtype=str) for p in paths]
    raw = pd.concat(frames, ignore_index=True)
    raw["ACH_DATE"] = pd.to_datetime(raw["ACH_DATE"], format="%Y%m%d")
    # '*' = suppressed small number. Keep it as missing, and count how many.
    raw["suppressed"] = raw["VALUE"].eq("*")
    raw["VALUE"] = pd.to_numeric(raw["VALUE"], errors="coerce")
    return raw


def to_wide(raw):
    raw = raw.assign(key=list(zip(raw["IND_CODE"], raw["MEASURE"])))
    raw = raw[raw["key"].isin(RENAME)]
    raw["col"] = raw["key"].map(RENAME)
    wide = raw.pivot_table(
        index=["ACH_DATE"] + GEO_COLS, columns="col", values="VALUE", aggfunc="first"
    ).reset_index()
    wide.columns.name = None
    wide["register_14plus"] = wide["reg_14_17"].fillna(0) + wide["reg_18plus"].fillna(0)
    wide["checks_14plus"] = wide["checks_14_17"].fillna(0) + wide["checks_18plus"].fillna(0)
    return wide


def icb_summary(wide):
    g = wide.groupby(["ACH_DATE", "ICB_CODE", "ICB_NAME", "COMM_REGION_NAME"], as_index=False)
    s = g.agg(
        practices=("PRACTICE_CODE", "nunique"),
        register_14plus=("register_14plus", "sum"),
        checks_14plus=("checks_14plus", "sum"),
        checks_14_17=("checks_14_17", "sum"),
        reg_14_17=("reg_14_17", "sum"),
    )
    # Sum numerators and denominators FIRST, then divide. Never average practice %s.
    s["coverage_pct"] = 100 * s["checks_14plus"] / s["register_14plus"]
    s["coverage_14_17_pct"] = 100 * s["checks_14_17"] / s["reg_14_17"]
    return s.sort_values(["ACH_DATE", "coverage_pct"], ascending=[True, False])


def known_issues(raw, wide):
    lines = ["# Known issues (generated)", ""]
    for d, sub in raw.groupby("ACH_DATE"):
        w = wide[wide["ACH_DATE"] == d]
        eng = 100 * w["checks_14plus"].sum() / w["register_14plus"].sum()
        lines += [
            f"## {d:%B %Y}",
            f"- Practices submitting: {w['PRACTICE_CODE'].nunique():,}. Non-submitting practices are absent, "
            "so ICB totals undercount both register and checks.",
            f"- ICBs: {w['ICB_CODE'].nunique()}, Sub-ICBs: {w['SUB_ICB_LOC_CODE'].nunique()}.",
            f"- Suppressed cells ('*'): {sub['suppressed'].sum():,} of {len(sub):,} "
            f"({100 * sub['suppressed'].mean():.2f}%). Treated as missing (lowers small-practice totals slightly).",
            f"- England coverage, financial year to date: {eng:.1f}% of the 14+ register.",
            "",
        ]
    lines += [
        "## Always true",
        "- Counts build up over the financial year (April to March), so mid-year months are NOT comparable "
        "with year-end figures. Compare ICBs within the same month only.",
        "- Checks done at a PCN hub and recorded outside the practice are not counted.",
        "- ICB boundaries changed on 1 April 2026. Do not join to pre-April-2026 ICB codes "
        "(e.g. the HCPLD 2024-25 file) without a sub-ICB to new-ICB lookup.",
        "- LDHCMI036/037 meaning is inferred, not confirmed. Get the data dictionary before using them.",
    ]
    return "\n".join(lines)


def chart(summary):
    latest = summary["ACH_DATE"].max()
    s = summary[summary["ACH_DATE"] == latest].sort_values("coverage_pct")
    eng = 100 * s["checks_14plus"].sum() / s["register_14plus"].sum()
    names = s["ICB_NAME"].str.replace("NHS ", "", regex=False).str.replace(
        " Integrated Care Board", "", regex=False)

    fig, ax = plt.subplots(figsize=(9, 11))
    ax.barh(names, s["coverage_pct"], color="#257de0", height=0.7)
    ax.axvline(eng, color="#666666", lw=1, ls="--")
    ax.set_ylim(-1.5, len(s) - 0.5)
    ax.text(eng + 0.3, -1.1, f"England {eng:.1f}%", color="#191919", fontsize=9, va="center")
    for y, v in enumerate(s["coverage_pct"]):
        if y < 5 or y >= len(s) - 5:  # label top and bottom five only
            ax.text(v + 0.3, y, f"{v:.1f}%", va="center", fontsize=8, color="#666666")
    ax.set_xlabel("% of learning disability register (14+) with a health check, financial year to date",
                  color="#666666", fontsize=9)
    ax.set_title(f"Health check coverage by ICB, April to {latest:%B %Y}", loc="left",
                 color="#191919", fontsize=12)
    ax.tick_params(colors="#666666", labelsize=8)
    for side in ["top", "right", "left"]:
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#cccccc")
    ax.grid(axis="x", color="#eeeeee")
    ax.set_axisbelow(True)
    fig.tight_layout()
    path = OUT / f"icb_coverage_{latest:%Y%m}.png"
    fig.savefig(path, dpi=150)
    return path


def main(paths):
    OUT.mkdir(exist_ok=True)
    raw = load(paths)
    wide = to_wide(raw)
    summary = icb_summary(wide)
    wide.to_csv(OUT / "ldhc_practice_clean.csv", index=False)
    summary.to_csv(OUT / "ldhc_icb_summary.csv", index=False)
    (OUT / "known_issues.md").write_text(known_issues(raw, wide))
    print("Chart:", chart(summary))
    print(summary.drop(columns="ACH_DATE").round(1).to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1:])
