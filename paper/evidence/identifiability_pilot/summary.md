# E2 — local warning vs profile likelihood (pilot)

- requested: 100
- successful: 100
- local warns / profile flat: 0
- local silent / profile flat (false negative): 0
- local warns / profile bounded (false positive): 50
- local silent / profile bounded: 49
- sensitivity (profile): None
- specificity (profile): 0.494949494949495

Against the bootstrap criterion (any parameter with relative
bootstrap standard error above 50 %):

- local warns / bootstrap unstable: 5
- local silent / bootstrap unstable: 0
- local warns / bootstrap stable: 45
- local silent / bootstrap stable: 49
- sensitivity (bootstrap): 1.0
- specificity (bootstrap): 0.5212765957446809

The two criteria disagree: the local warning is a sensitive screen
for bootstrap instability but a poor proxy for profile flatness.
The manuscript therefore calls it a **local covariance-based
warning**, not an identifiability test. The profile criterion is
*no unbounded 95 % profile interval at the stored RSS threshold*.
The pilot is a stratified sample, not the full 2 969 spectra.
