# Results — Bank Reconciliation Automation

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Items reconciled:** 60
- **Matched items:** 49
- **Match rate %:** 81.67
- **Breaks to investigate:** 11
- **Net difference (AED):** 20127.69
- **Gross break value (AED):** 41521.11
- **Largest single break (AED):** 6954.88
- **Breaks older than 30 days:** 6
- **Total book_amount_aed (AED):** 5318795.01
- **Total statement_amount_aed (AED):** 5298667.32

## Interpretation

- Match rate 81.7%; 11 break(s) worth AED 41,521 gross need clearing.
- Ageing rule: breaks older than 30 days are escalated — old reconciling items are where errors hide.
- Tolerance: differences up to AED 0.01 treated as matched (rounding only).

Full detail: `outputs/summary.csv`.
