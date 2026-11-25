# Final-engine checks

- `corpus-diff.json`: the default configuration of the reported engine against
  build `1dda2ea`, which ran the prospective evaluations, on the 141 893 spectra of
  the full corpus (reports identical except run times).
- `m9_negative_control.json`: M9 panel a with a declared accuracy of 12 % and
  the accuracy rule over all candidates (scope of the policy, S7).
- `s3_scope_guard.json`: 20 S3 spectra with and without
  `--accuracy-all-candidates` at the default 0.3 % (identical selections).
