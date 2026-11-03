# E2 — local warning vs profile likelihood (pilot)

- requested: 100
- successful: 100
- local warns / profile flat: 1
- local silent / profile flat (false negative): 1
- local warns / profile bounded (false positive): 49
- local silent / profile bounded: 49
- sensitivity (profile): 0.5
- specificity (profile): 0.5

Against the bootstrap criterion (any parameter with relative
bootstrap standard error above 50 %):

- local warns / bootstrap unstable: 4
- local silent / bootstrap unstable: 1
- local warns / bootstrap stable: 46
- local silent / bootstrap stable: 49
- sensitivity (bootstrap): 0.8
- specificity (bootstrap): 0.5157894736842106

The two criteria disagree: the local warning is a sensitive screen
for bootstrap instability but a poor proxy for profile flatness.
The manuscript therefore calls it a **local covariance-based
warning**, not an identifiability test. The profile criterion is
*no unbounded 95 % profile interval at the stored RSS threshold*.
The pilot is a stratified sample, not the full 2 969 spectra.
