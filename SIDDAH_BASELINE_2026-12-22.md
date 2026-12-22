# SIDDAH synthetic baseline — 2026-12-22

Source: [CI 51](https://github.com/muqawiloman/hisana-oman/actions/runs/51032628586), commit `9c3edb0fc2dde342e6aaf0ad625f35c9b87fb89d`, Python 3.12.16. Reproduce with `python -m unittest discover -v`, `python evaluate_siddah.py`, `python benchmark_siddah.py` at that commit. 31 unit tests passed. Passing CI is not a performance acceptance gate.

## Historical synthetic regression (fusion)

| Actual | Suspected fraud | Uncertain | Low observed risk |
|---|---:|---:|---:|
| Fraud | 6 | 22 | 4 |
| Benign | 0 | 18 | 14 |

Recall 6/32 = 18.75%; false positives 0/32; fraud low-risk 4/32 = 12.5%; uncertain 40/64 = 62.5%. Reported review rate 71.875% includes suspected fraud. Arabic recall 6/16; English recall 0/16. No high-risk predictions. Synthetic targets not met; production_ready=false. Zero observed false positives does not establish zero population risk.

## Shadow experiment (calibration only)

Baseline recall 2/16; dual-model agreement 7/16; both 0/16 false positives and 3/16 fraud as low risk. Fixed 12-example shadow challenge: baseline detected 0/6 fraud, shadow 3/6; both 0/6 false positives. No runtime change. These are inspected synthetic sets, not independent final validation. Correlated lexical models are not independent evidence.

## Next experiment

Prioritize English recall and unsafe low-risk predictions without increasing benign alerts. Freeze historical regression; use separate scenario groups for training, calibration and new evaluation. Compare multiple fixed seeds and report confusion counts, abstentions and per-language results. Do not promote a threshold based on historical test results. No production change authorized.

## External data screening

[UCI 327](https://doi.org/10.24432/C51W2X), Mohammad and McCluskey, CC BY 4.0, 11,055 rows, 30 integer features: candidate for separate website-feature evaluation only. [UCI 379](https://doi.org/10.24432/C5B301), Abdelhamid, CC BY 4.0, 1,353 rows, 9 features: three-class labels require explicit handling. Neither downloaded nor row-level privacy audited; no ingestion approved. PhiUSIIL contains original URLs/domains and is excluded pending privacy review. No external data used in this baseline.
