# Full-corpus descriptive pass — 2026-10-31

One `quick` pass over all 142,691 spectra with the current release binary,
24 workers, traces enabled and uncertainty disabled. This is a descriptive
corpus-wide survey; it is not used by the confirmation or final-test primary
evidence.

| measure | value |
| --- | ---: |
| spectra | 142,691 |
| answered | 132,144 |
| abstained | 10,547 (7.39 %) |
| `Valid` / `Qualified` / `Rejected` | 65,234 / 66,910 / 10,547 |
| real spectra answered / abstained | 48,354 / 9,825 (16.89 %) |
| synthetic spectra answered / abstained | 83,790 / 722 (0.85 %) |
| Lin-KK failures | 7,606 (5.33 %) |
| errors / failures | 0 / 0 |

The 2026-10-25 snapshot answered 131,056 and abstained on 11,635 (8.15 %).
The difference is the quick candidate set: the current release always proposes
the six literature diffusion/Gerischer shapes (`ws_series`, `gerischer`,
`rc_g_g`, `randles_ws`, `randles_no_c`, `finite_open`), while the older quick
set did not. The extra answers are dominated by `eis-gpt` (+962),
`batterydev-unlabeled` (+66) and `batterydev-all` (+36). Lin-KK is identical
(7,606 failures).

The primary full-mode confirmation and final-test evidence uses the
24-candidate set, which already includes those shapes, and is unchanged.

Source: `/home/alukard/github/eis-infer-full-run/quick-20261031/` (per-spectrum
output, not committed); tracked summaries in
`/home/alukard/github/eis-infer-rs-v0.2/benchmarks/production-20261031/`.
