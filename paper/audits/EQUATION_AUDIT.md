# Equation audit

**Status:** every published equation has a code anchor; three corrections are
recorded against the historical draft.  
**Scope:** `paper/MANUSCRIPT.md` and `paper/SUPPLEMENT.md` §S18.

## 1. Checklist

| equation | symbol domain | code anchor | test | status |
| --- | --- | --- | --- | --- |
| $\omega = 2\pi f$ | f > 0 | `eis-core/src/spectrum.rs`, `eis-fit` element models | element unit tests | pass |
| $Z_R, Z_C, Z_L$ | SI units | `eis-core/src/circuit` | element tests | pass |
| $Z_{CPE} = 1/(Q(j\omega)^\alpha)$ | 0 < α ≤ 1 | `eis-core/src/circuit` | CPE recovery | pass |
| series / parallel | complex | `eis-core/src/circuit` | composition tests | pass |
| RSS objective | $w_i$ absent | `eis-fit/src/fitting` | fit tests | pass |
| relative RMSE | per-point normalisation | `pipeline/split.rs::test_relative_rmse` | `split.rs` | pass |
| AIC / AICc / BIC | n, k, n−k−1 > 0 | `eis-fit/src/stats.rs` | ranking tests | pass |
| $\Delta_i$, $w_i$ | candidate set | `eis-fit/src/stats.rs` | ranking tests | pass |
| Jaccard | truncated Top-5 | `report/model/analysis/stability.rs` | `top5_analysis` | pass |
| entropy, margin | vote distribution | `report/model/analysis/stability.rs` | `top5_analysis` | pass |
| coverage | all spectra | campaign harnesses | confirmation tables | pass |
| Top-k, MRR | eligible labelled | campaign harnesses | confirmation tables | pass |
| envelope | per frequency | `report/model/analysis/envelope.rs` | `split.rs` | pass |
| profile likelihood | per parameter | `eis-fit/src/uncertainty` | uncertainty tests | pass |
| DRT integral | τ > 0 | `eis-fit/src/drt` | DRT tests | pass |
| Wo/Ws mapping | Y, B | external comparator | Track C/D | pass |
| element equations | 8 elements | `pyimpspec` 5.2.0 | 160/160 vectors; max relative complex error 1.53e-15 | pass |

## 2. Corrections against the draft

1. **Relative RMSE.** The draft formula
   $\sqrt{\sum|\Delta|^2/\sum|Z|^2}$ does not match the implementation, which
   normalises each point by its own $|Z_i|^2$ and averages over $n$. The
   supplement publishes the implemented form and names the function.
2. **Information weights.** The draft text could be read as a probability of
   the physical circuit; the supplement states that $w_i$ is conditional on the
   evaluated candidate set.
3. **Information-criterion count.** The supplement now states that $n=2N$ is
   the scalar observation count (two real residuals per complex frequency),
   matching `crates/eis-fit/src/stats.rs`; the main text already used
   $n_{\mathrm{eff}}=2N$.

## 3. Units and conventions

- frequency in Hz, angular frequency in rad/s;
- impedance in Ω, capacitance in F, CPE $Q$ in S·s^α (not called capacitance);
- capacitive arcs with $Z'' < 0$;
- parameters follow the depth-first AST order.

## 4. Not published as equations

- any probabilistic interval, because none is calibrated;
- any abstention threshold, because none transfers across banks;
- any DRT-to-mechanism mapping, because the evidence is candidate generation
  only.

## 5. Gate

- [x] every equation is present and non-empty;
- [x] every equation has a code anchor;
- [x] symbols and units are defined once;
- [x] the draft mismatches are corrected in the supplement;
- [x] no equation without a test or a frozen campaign behind it.
