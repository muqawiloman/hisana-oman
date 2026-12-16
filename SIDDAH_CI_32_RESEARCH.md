# SIDDAH research checkpoint — 2026-12-16

Baseline commit: `c37c40697eaa26179c790616438276dc02f8add8`. [CI run 32](https://github.com/muqawiloman/hisana-oman/actions/runs/49856526197) completed successfully; unittest, evaluate_siddah.py and benchmark_siddah.py steps passed. Reproduce with `python -m unittest discover -v`, `python evaluate_siddah.py`, `python benchmark_siddah.py`.

Synthetic only: 144 training, 32 calibration (16 per class), 64 historical regression (32 per class). Scenario families are disjoint; historical regression is already inspected and not a pristine holdout.

| Model | Fraud alerts / fraud | False alerts / benign |
|---|---:|---:|
| Bayes | 28/32 | 10/32 |
| Neural default | 13/32 | 15/32 |
| Neural threshold experiment | 6/32 | 6/32 |
| Fusion | 3/32 | 0/32 |

Selected threshold 0.8973: calibration 8/16 fraud alerts, 0/16 false alerts. A 5% empirical cap with 16 negatives permits zero false alerts only; it does not establish population FPR. Fusion sent 29/32 fraud and 22/32 benign to uncertain; review rate including alerts 54/64. English fusion alerts 0/16 fraud; Arabic 3/16. P95 0.000371919 seconds on CI, not mobile latency. Reject threshold promotion: recall regression. No probability calibration or production readiness established.

Next experiment: predeclare candidate neural configurations and select using family-disjoint calibration only; report recall, FPR, abstention and language breakdown. Freeze a fresh family holdout before evaluation; do not tune on it. No runtime changes in this checkpoint.

External candidate: Mohammad and McCluskey (2012), Phishing Websites, UCI, donated 2015-03-25, https://doi.org/10.24432/C51W2X, CC BY 4.0, 11,055 rows and 30 integer features. Schema is numeric, but actual archive has not been inspected or imported. Verify numeric-only rows, license attribution, checksum, duplicate/conflicting labels and provenance before use. No domain/time identifiers for robust grouped splits; no direct transfer to message fraud. Do not visit live URLs. No personal data or paid services. Modern alternative PhiUSIIL (https://archive.ics.uci.edu/dataset/967/phiusil-phishing-url-dataset) includes raw URLs and domains; defer pending privacy review and leakage audit of derived features.
