# Bank Reconciliation Automation

**Line-by-line matching with break ageing and escalation over 30 days.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Month-End Close & Consolidation · Tools: Python, pandas

![Bank Reconciliation Automation — dashboard summary from sample data](outputs/dashboard.png)
*Dashboard computed from this project's synthetic sample data by running the code — KPI cards, chart and detail view. Not real company results.*

![Bank Reconciliation Automation — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Results at a glance (synthetic sample)

| Metric | Sample value |
|---|---:|
| Items reconciled | 60 |
| Matched items | 49 |
| Match rate % | 81.67% |
| Breaks to investigate | 11 |
| Net difference (AED) | 20,128 |
| Gross break value (AED) | 41,521 |

> **Insight:** Match rate 81.7%; 11 break(s) worth AED 41,521 gross need clearing.

## Why this matters
Manual bank reconciliations consume close days and let old breaks age unnoticed.

## Method
1. Match two sources line by line within a rounding tolerance.
2. Age and value the breaks.
3. Escalate breaks older than 30 days.

## What this proves — work with me on
This project demonstrates month-end close automation and reconciliation trackers — and consolidation packs with intercompany eliminations agreed before close. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

I build tools like this for finance teams and founders — start here: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python bank_reconciliation_automation.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (60 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `bank_reconciliation_automation.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Month-end close, Reconciliations, Consolidation, IFRS awareness · Python, pandas

## Limitations
This is a method demonstration on invented data. Production use needs your chart of accounts, policies and controls wired in — that adaptation is exactly the consulting work.

---
Related projects: [month-end-close-checklist-automation](https://github.com/kabilanramachandran/month-end-close-checklist-automation) · [balance-sheet-reconciliation-tracker](https://github.com/kabilanramachandran/balance-sheet-reconciliation-tracker)
