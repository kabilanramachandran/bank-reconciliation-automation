# Bank Reconciliation Automation

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Month-End Close & Consolidation · **Tools:** Python, pandas

## Problem
Manual bank reconciliations consume close days and let old breaks age unnoticed.

## What this project does
Line-by-line matching with break ageing and escalation over 30 days.

## Method
1. Match two sources line by line within a rounding tolerance.
2. Age and value the breaks.
3. Escalate breaks older than 30 days.

## How to run
```bash
pip install -r requirements.txt
python bank_reconciliation_automation.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (60 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `bank_reconciliation_automation.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Month-end close, Reconciliations, Consolidation, IFRS awareness · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Items reconciled: 60
- Matched items: 49
- Match rate %: 81.67
- Breaks to investigate: 11
- Net difference (AED): 20127.69
- Gross break value (AED): 41521.11

Full results: `outputs/results.md`.
