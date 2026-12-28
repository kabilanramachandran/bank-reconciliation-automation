#!/usr/bin/env python3
"""Bank Reconciliation Automation

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python bank_reconciliation_automation.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Bank Reconciliation Automation", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_bank_reconciliation_automation():
    df = load_data()

    df["difference"] = (df["book_amount_aed"] - df["statement_amount_aed"]).round(2)
    df["status"] = df["difference"].apply(lambda d: "Matched" if abs(d) <= 0.01 else "Break")
    breaks = df[df["status"] == "Break"].copy()
    metrics = {
        "Items reconciled": int(len(df)),
        "Matched items": int((df["status"] == "Matched").sum()),
        "Match rate %": round(float((df["status"] == "Matched").mean() * 100), 2),
        "Breaks to investigate": int(len(breaks)),
        "Net difference (AED)": round(float(df["difference"].sum()), 2),
        "Gross break value (AED)": round(float(breaks["difference"].abs().sum()), 2),
        "Largest single break (AED)": round(float(breaks["difference"].abs().max()), 2) if len(breaks) else 0,
        "Breaks older than 30 days": int((breaks["age_days"] > 30).sum()) if len(breaks) else 0,
        "Total book_amount_aed (AED)": round(float(df["book_amount_aed"].sum()), 2),
        "Total statement_amount_aed (AED)": round(float(df["statement_amount_aed"].sum()), 2),
    }
    summary = breaks.sort_values("difference", key=lambda s: s.abs(), ascending=False).round(2) if len(breaks) else df.head(0)
    notes = [
        f"Match rate {metrics['Match rate %']:.1f}%; {len(breaks)} break(s) worth AED {metrics['Gross break value (AED)']:,.0f} gross need clearing.",
        "Ageing rule: breaks older than 30 days are escalated — old reconciling items are where errors hide.",
        "Tolerance: differences up to AED 0.01 treated as matched (rounding only).",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_bank_reconciliation_automation()
    write_outputs(_metrics, _summary, _notes)
