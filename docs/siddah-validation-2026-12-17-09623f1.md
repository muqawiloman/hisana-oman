# SIDDAH validation — 2026-12-17

Source commit: `09623f1e1dfb4c401607e1c24a0ddd3fb0f92070`. [CI run](https://github.com/muqawiloman/hisana-oman/actions/runs/50074756174) completed successfully; 25 unit tests ran. Metrics transcribed from job 154379340458.

Synthetic corpus: 192 training, 32 calibration, 64 historical regression (288 total). Calibration and historical families are separately listed in CI. Historical regression has already been inspected and is not an independent final test.

| Method | Fraud recall | Benign false positive rate | Accuracy |
|---|---:|---:|---:|
| Bayes | 56.25% | 15.625% | 60.9375% |
| Neural | 43.75% | 31.25% | 53.125% |
| Neural threshold experiment (0.921) | 15.625% | 18.75% | — |
| Fusion | 12.5% | 0% | — |

Fusion: 4/32 fraud flagged, 0/32 benign flagged, 48/64 uncertain (75% review rate), p95 0.693 ms on CI only. Arabic recall 25%, English recall 0%. Zero observed false positives is not proof of zero population risk. Threshold experiment did not change runtime and is not probability calibration. Synthetic targets not met; production_ready=false. CI success is not a performance acceptance result.

Next experiment should improve recall and review burden jointly, with calibration-only model selection and a fresh family-disjoint evaluation reserved until configuration is frozen. Do not promote the threshold or deploy. No improvement versus previous commit is asserted without paired metrics.

External candidate: Mohammad & McCluskey (2012), Phishing Websites, UCI, https://doi.org/10.24432/C51W2X, CC BY 4.0, 11,055 records and 30 integer features. Official schema contains derived website attributes rather than raw URLs; verify downloaded schema and provenance before use. Historical website features are not equivalent to Arabic/English message inputs; evaluate separately, do not merge directly. No external data imported in this run.
