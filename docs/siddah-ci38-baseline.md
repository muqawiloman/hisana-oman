# SIDDAH synthetic regression baseline — 2026-12-18

Source: [CI 38](https://github.com/muqawiloman/hisana-oman/actions/runs/50246723087), commit `9ff648db233e797a668b313997f5296fe6afaa9f`. Python 3.12.16; 25 unit tests passed. Reproduce with `python -m unittest discover -v`, `python evaluate_siddah.py`, `python benchmark_siddah.py`.

Corpus: 216 training, 32 calibration, 64 historical test (32 fraud, 32 benign). Historical test already inspected; not an independent final evaluation.

| Model | Fraud recall | False positive rate | Accuracy |
|---|---:|---:|---:|
| Bayes | 18/32 | 4/32 | 39/64 |
| Neural | 10/32 | 9/32 | 29/64 |
| Fusion | 4/32 | 0/32 | not reported |

Fusion: Arabic recall 4/16; English 0/16; 3 fraud classified low observed risk. Reported review rate 0.71875; matrix uncertain count 42/64 = 0.65625, so review-rate definition requires audit (do not equate the two). P95 0.676 ms on CI runner only. Synthetic targets not met; production_ready false. Neural threshold experiment 0.8578: calibration recall 7/16, FPR 0/16; historical recall 7/32, FPR 5/32. Runtime unchanged; probabilities not calibrated. Do not select thresholds using historical test.

External candidate: Mohammad & McCluskey, Phishing Websites, UCI, https://doi.org/10.24432/C51W2X, CC BY 4.0, 11,055 rows, 30 integer features. Not imported or audited at row level; website features are not message labels. No personal data or raw URLs imported. Before use verify schema, provenance, duplicate groups and label mapping; keep separate from text evaluation. No real-world performance claim.

Next: audit review metric, improve neural representation using training/calibration only, freeze configuration before new family-held-out evaluation. No production deployment authorized.
