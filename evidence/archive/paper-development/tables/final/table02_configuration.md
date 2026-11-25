# Table 2 — frozen configuration

| item | value |
| --- | --- |
| QC scope | full measurement |
| train sufficiency | structural; ratio warning only |
| optimizer | LM multistart, log-uniform |
| starts | 1 024 |
| root seed | 42 |
| split | random-log-frequency, 20 %, seed 7 |
| ranking | AICc, likelihood term scaled to the effective sample size (Lin-KK residual correlation, floor 0.2) |
| Top-5 | canonical unique certified models |
| prediction output | disagreement envelope only |
| probabilistic intervals | disabled |
| confidence set | descriptive, calibrated = false |
| universal abstention | disabled |
| DRT | auxiliary candidate generation |
| identifiability | topology-conditioned |
| decision states | 12 (9 validity checks, 3 consensus states) |
