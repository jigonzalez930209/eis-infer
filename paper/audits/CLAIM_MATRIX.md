# Claim matrix

Every claim of the abstract and the conclusions, the registry tokens or files
that support it, and the scope of the evidence. Values are in
`paper/results_registry.json` (`scripts/paper/registry_build.py`).

| claim | evidence | scope | status |
| --- | --- | --- | --- |
| On labelled synthetic spectra the selected circuit is the generating one in most in-library spectra; the commitments are mostly correct; out-of-library spectra rarely reach a commitment | `R-S3-TOP1`, `R-S3-TOP5`, `R-S3-RESOLVED-CORRECT`, `R-S3-OOL-FALSE` | development (S3) | supported |
| An independent simulator gives the same picture; most misses are networks of the same or nearly the same impedance | `R-M9A-TOP1`, `R-M9B-TOP1`, `R-M9A-FOSTER`, `R-M9A-AMBIGUOUS`, `R-M9B-AMBIGUOUS` | development (M9) | supported |
| On the same 80 spectra EIS-Infer names the exact topology far more often than AutoEIS, in seconds | `R-E1-ENGINE-EXACT`, `R-E1-AUTOEIS-EXACT`, `R-E1-AUTOEIS-SECONDS`, `R-M9-SECONDS` | external comparison, one AutoEIS configuration | supported |
| The prospective laboratory test failed its accuracy criteria and passed its safety criteria | `R-T7-Q1`, `R-T7-Q2`, `R-T7-Q3`, `R-T7-Q4`; `paper/evidence/test-7/results.json`; `paper/manifests/test-7-*.json` | prospective | supported (fail reported) |
| With the chain de-embedded and the accuracy declared at the chain floor of the standards, the built topology is the selected circuit of the laboratory cells | `R-CAL-CHAIN`, `R-T7C-CLASS`, `R-T7C-CANONICAL`, `R-T7C-FALSE`; `paper/evidence/calibration/`, `paper/evidence/accuracy-window/summary.json` | exploratory, post hoc, same spectra | supported, labelled exploratory |
| An accuracy declared from the spectrum's own Lin-KK residual, before any circuit is fitted, recovers the built class without standards | `R-AW-RATIO`, `R-T7C-NOISE-CLASS`, `R-T7R-NOISE-CLASS`, `R-L-CLASS`, `R-D12-CLASS` and their `-FALSE` entries | exploratory, dummy cells only | supported, labelled exploratory |
| In a blind test registered before download, the noise-floor rule selects the built class of every public resistor–capacitor sweep without a wrong commitment, and hides the diffusion of the ferri/ferrocyanide cells | `R-T8P-Q1`, `R-T8P-Q1-LOW`, `R-T8P-Q2`, `R-T8P-Q3`, `R-T8P-Q5`, `R-T8P-RULE-MIN`, `R-T8P-RULE-MAX`; `paper/protocols/test-8-public/`, `paper/evidence/test-8-public/result.json` | blind external, groups A and D (P2 excluded before any run, deviation 1) | supported (fail on Q5 reported) |
| On laboratory ferricyanide spectra a pre-specified confirmation test failed (diffusion element selected in 8/18); in a subset chosen afterwards, the glassy-carbon diffusion impedance at 1 Hz scaled with concentration with slope −0.99 ± 0.20, as planar diffusion predicts | `R-T9-CONF-T1`, `R-T9-GC-DIFF`, `R-T9-GC-TOP5`, `R-T9-SLOPE`, `R-T9-SLOPE-SE`, `R-T9-SLOPE-N`; `paper/evidence/test-9/` | confirmation (spectra seen before), post hoc subset | supported (fail reported; subset post hoc) |
| The accuracy policy is for measured spectra, not model-generated ones | `paper/evidence/equivalence/m9_negative_control.json`, `s3_scope_guard.json` | development | supported |
| On unseen measured spectra the engine behaves as on development spectra of the same datasets | `R-RES-COVERAGE-SHIFT`, `R-RES-STATES-SHIFT`, `R-RES-KK-SHIFT`, `R-RES-INVALID-SHIFT`; `paper/protocols/reserved/` | prospective | supported |
| The default configuration of the reported engine reproduces build `1dda2ea`, which ran the prospective evaluations | `paper/evidence/equivalence/corpus-diff.json` (141 893 spectra, identical except run times) | full corpus | supported |
| No claim of mechanism or structural identifiability | Introduction, Discussion | framing | disclosed |
