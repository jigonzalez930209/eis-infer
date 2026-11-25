# Equation audit

**Scope:** the numbered equations of `paper/MANUSCRIPT.md` and the formulas of
`paper/SUPPLEMENT.md` S3, against engine `be536a4`.

## 1. Checklist

| equation | code anchor | test | status |
| --- | --- | --- | --- |
| (1) relative RSS, $\sum_i \lvert (Z_i^{obs}-Z_i^{model})/\lvert Z_i^{obs}\rvert\rvert^2$; relative RMSE $\sqrt{RSS/N}$ | `crates/eis-fit/src/fitting` (per-point weight $1/\lvert Z_i\rvert$), `fitting/widen.rs::relative_rmse` | `eis-fit` fitting tests | pass |
| (2) effective AICc, $n = 2N$, $\hat c = 1/f$ | `crates/eis-fit/src/fitting/result.rs::ranking_statistics`, `crates/eis-fit/src/stats.rs` | ranking tests | pass |
| $f = (1-\rho)/(1+\rho)$, floored at 0.2; $\rho = \cos(\pi p)$ from Lin-KK sign changes | `crates/eis-fit/src/kk/mod.rs` (lines with `sign_change_fraction`, `EFFECTIVE_FRACTION_FLOOR`) | Lin-KK tests | pass |
| (3) fixture $Z_{obs} = g (Z + j\omega L)/(1 + j\omega C (Z + j\omega L))$ and its inverse | `crates/eis-fit/src/fixture.rs::FixtureModel::{response, deembed}` | `a_known_fixture_is_recovered`, `deembed_is_the_inverse_of_response` | pass |
| fixture fit: least squares on the relative residuals of all standards, equal weight per standard | `crates/eis-fit/src/fixture.rs::fit_fixture`, `crates/eis-pipeline/src/commands.rs` (`CalibrateStandard`, weight 1) | `standards_of_different_magnitude_weigh_alike` | pass |
| chain floor $\max \lvert Z_d - R\rvert / R$ over the de-embedded standards | `crates/eis-fit/src/fixture.rs::FixtureModel::standard_deviations` | `standards_of_different_magnitude_weigh_alike` | pass |
| (4) $RSS_a = RSS + N a^2$ in place of RSS in (2) | `crates/eis-fit/src/fitting/result.rs::ranking_rss` ($2N$ residuals × $(a/\sqrt 2)^2$, `crates/eis-pipeline/src/pipeline/pass.rs`) | pipeline tests | pass |
| accuracy parsimony over all candidates ($a \ge 1$ %) | `crates/eis-pipeline/src/pipeline/accuracy.rs::{reduce_all_within, all_candidates_active}` | `crates/eis-pipeline/tests/candidates.rs` | pass |
| submodel rule (default 0.3 %), active when the Lin-KK residual is at most $a/4$ | `crates/eis-pipeline/src/pipeline/accuracy.rs::{resolves_below_accuracy, accuracy_reduction}` | pipeline tests | pass |
| identifiability: RSS at half and twice a value above $RSS + 3.84\,RSS/(2N-k)$ | `crates/eis-fit/src/uncertainty/methods.rs` | uncertainty tests | pass |
| noise rule $a = \max(1\,\%, 3\,\varepsilon_{KK})$ | not in the engine: the user computes it from the reported Lin-KK residual (`lin_kk.relative_rms`) and passes it with `--instrument-accuracy` and `--accuracy-floor`; evaluated by `scripts/paper/accuracy_window.py` | sweep evidence | pass |

## 2. Units and conventions

- frequency in Hz, angular frequency in rad/s;
- impedance in Ω, capacitance in F, CPE $Q$ in S·s^n (not called capacitance);
- declared accuracy and residuals are fractions of $\lvert Z\rvert$;
- capacitive arcs with $Z'' < 0$.

## 3. Not published as equations

- a probability of a circuit: support-set membership assigns none;
- a transferable abstention threshold;
- a DRT-to-mechanism mapping (the DRT only proposes candidates).
