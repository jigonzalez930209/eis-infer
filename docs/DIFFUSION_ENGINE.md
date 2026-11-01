# EIS-Infer v0.3: diffusion-complete engine

**Status:** development release on top of the paper engine (v0.2).
**Paper numbers:** unchanged. Every number in `paper/` was produced by the
v0.2 engine (commit `2a33ba3`) and is frozen; nothing here re-states them.

## 1. What changed

### 1.1 Distributed elements (`eis-core`)

The **default** engine works with the classical distributed elements `W`,
`Wo`, `Ws` and `G`. Five **extended** elements are available behind one
flag — `extended_diffusion` in `AnalysisConfig`, `--extended-diffusion` on
`eis analyze` and `eis bench`, `extended_diffusion=True` in Python and
`"extended_diffusion": true` in the WASM `fit` request. Without the flag the
extended elements are never proposed, and an explicit candidate, a reference
circuit or a WASM fit that uses one is rejected with a message naming the
flag (`AnalysisConfig::validate_elements`).

The five extended elements Each has a closed-form transfer
function and an analytic gradient (`crates/eis-core/src/diffusion.rs`,
`element.rs`, `derivative.rs`).

| token | element | `Z` | parameters | special cases |
|---|---|---|---|---|
| `Wog` | generalised finite Warburg, reflective | `R coth(x)/x`, `x = (jωτ)^φ` | `R`, `τ`, `φ` ∈ [0.2, 0.75] | `φ = ½` is `Wo`; the blocking transmission line with a CPE interface (Bisquert) |
| `Wsg` | generalised finite Warburg, transmissive | `R tanh(x)/x`, `x = (jωτ)^φ` | `R`, `τ`, `φ` ∈ [0.2, 0.75] | `φ = ½` is `Ws` |
| `Gf` | fractal Gerischer | `R/(1 + jωτ)^α` | `R`, `τ`, `α` ∈ [0.2, 1] | `α = ½` is `G`; `α = 1` is a parallel RC |
| `Gs` | finite-length Gerischer | `R/(s tanh(φ s))`, `s = √(1 + jωτ)` | `R`, `τ`, `φ` ∈ [0.05, 5] | `φ → ∞` is `G` |
| `Wsph` | bounded spherical diffusion | `R tanh(x)/(x − tanh x)`, `x = √(jωτ)` | `R`, `τ` | low frequency: `C = τ/(3R)` plus `R/5` |

The identities are tests (`crates/eis-core/tests/diffusion.rs`), and so is
the parity of every analytic gradient with a central difference
(`tests/derivative.rs`).

### 1.2 In-band identifiable form (`eis_core::limits`)

`in_band_form(circuit, values, band)` replaces every finite element whose
corner lies more than one decade outside the band by its limit (`R` or `C`
below the corner, `W` or a CPE above it) and a CPE of exponent ½ by `W`,
then merges the series resistors. Two circuits with the same form cannot be
told apart by any fit of that band. The benchmark scores against it
(`top1_identifiable`).

### 1.3 Candidate pool (`eis-pipeline`)

- The semi-infinite Randles circuit `R0-p(R1,CPE1)-W1` is now proposed for
  every spectrum (literature tier). Its old gate (low-frequency tail and an
  in-band DRT peak) kept the truth out of the pool on 19 of the 22
  `frozen500` `randles_w` misses.
- **Diffusion tier**: the Randles circuit with a Gerischer element
  (`R0-p(R1,CPE1)-G1`) joins the classical literature shapes; with
  `extended_diffusion`, every extended element in its canonical position,
  with reserved budget slots — after the charge-transfer arc
  (`R0-p(R1,CPE1)-X1`, `X` ∈ `Wog`, `Wsg`, `Gf`, `Gs`, `Wsph`) and in series
  with the ohmic resistance (`R0-Wog1`, the blocking transmission line;
  `R0-Wsg1`; `R0-Gf1`). Without it a finite element's in-band shape is
  absorbed by a ladder of two or three RC arcs, from which the neighbourhood
  cannot reach the Randles form in one edit.
- **Neighbourhood search** (`candidates/neighbours.rs`,
  `pipeline/neighbourhood.rs`): after the library pass, the three best
  distinct models — and the best model carrying a diffusion element,
  wherever it ranks — are expanded by one edit: element limits and
  reductions, removal of a whole arc, exchanges inside the diffusion family along physical kinship
  (`W`↔`Wo`/`Ws`/`G`; with `extended_diffusion` also `Wo`→`Wog`, `Wsph`;
  `Ws`→`Wsg`; `G`→`Gf`, `Gs`),
  `C`→`CPE`, `±L`, `+W`. Neighbours are warm-started from the parent and
  fitted with 256 starts (the library keeps 1 024); a second round runs
  around a new leader; a library fit one edit away from a good model that
  is out of contention is refitted from the warm start (a local minimum of
  the multistart).
- A neighbour must earn its place on its own evidence, not on the policy
  written for the library:
  - a **reduction** is proposed only if, with the replaced element matched
    to the parent inside the band, it reproduces the parent within twice
    the parent's relative RMSE at every frequency;
  - every neighbour joins the pool only if its AICc beats its parent's by
    Akaike evidence (ΔAICc ≥ 2), and one that **adds a diffusion element**
    only if it beats the parent by more than the parsimony window;
  - at the end of the search a neighbour stays only if it beats the best
    **library** model by ΔAICc ≥ 2 too: the neighbourhood changes the answer
    only when it finds evidence beyond the library, never inside its tie.
  Without these rules the production parsimony window (ΔAICc 8) promotes
  simplifications the data reject, the diffusion protection keeps tails
  fitted to the noise, and seed-dependent equivalent variants (which arc
  becomes a capacitor) cost stability on real banks.
- `--no-neighbours` disables the search; `--candidates 'a;b;c'` fits and ranks
  exactly the given circuits (a harmonized comparison with another tool).

### 1.4 Diffusion protection (`eis_fit::stats::diffusion`)

The parsimony tie-break still never promotes a simpler model across a
diffusion drop, unless the data cannot tell the two fitted models apart:
when the simpler model reproduces the complex one within twice the complex
model's relative RMSE at every measured frequency
(`eis_core::impedance_discrepancy`), the dropped element is not evidence of
a process — a tail fitted to the noise, a finite element at its lumped
limit, a generalised element mimicking a capacitor or an RC arc. A simpler
model may carry more diffusion than the complex one (a CPE of exponent ½
replaced by `W`). The fractal Gerischer's exponent stops at 0.95: `α = 1` is
exactly `p(R, C)`, which the library already carries.

### 1.5 Benchmark (`eis bench`, `eis bench-stability`, `eis_pipeline::bench`)

`eis bench --bank <dir> --runs <dir> --out <json> [--compare <json>]`
analyses a bank with a `truth.csv`, resumes interrupted runs, and scores
`top1`, `top1_identifiable`, `top5`, `top5_identifiable`, `in_pool`,
`in_window` and `answered`, overall and per family; `--score-only` scores
stored runs of any engine version with the same definitions; `--seed`
changes the multistart root seed. `eis bench-stability --reports a.json
b.json …` compares scored runs of one bank under different seeds: the
spectra whose selected topology is identical under every seed, those that
are also correct, and the mean pairwise agreement.

`datasets/banks/eisbench-d` (384 spectra, 16 families × 24, 10 mHz – 100 kHz,
8 points per decade, 1 % noise, seeds disjoint from `frozen500`) is the
diffusion-complete held-out bank: every distributed element in its usual
circuit plus two non-diffusive controls. It is generated by
`cargo run --release -p eis-pipeline --example diffusion_bench`.

## 2. Results

### 2.1 Synthetic banks

| metric | `frozen500` v0.2 | `frozen500` v0.3 | `eisbench-d` v0.2 | `eisbench-d` v0.3 | `eisbench-d` v0.3 `--extended-diffusion` |
|---|---|---|---|---|---|
| Top-1 (exact topology) | 411/512 (80.3 %) | 450/512 (87.9 %) | 117/384 (30.5 %) | 180/384 (46.9 %) | 326/384 (84.9 %) |
| truth in the raw Top-5 | 458/512 (89.5 %) | 482/512 (94.1 %) | 125/384 (32.6 %) | 179/384 (46.6 %) | 325/384 (84.6 %) |
| truth fitted at all | 474/512 (92.6 %) | 504/512 (98.4 %) | 128/384 (33.3 %) | 183/384 (47.7 %) | 351/384 (91.4 %) |
| truth within ΔAICc 8 | 467/512 (91.2 %) | 495/512 (96.7 %) | 127/384 (33.1 %) | 182/384 (47.4 %) | 337/384 (87.8 %) |
| answered | 512/512 (100.0 %) | 512/512 (100.0 %) | 384/384 (100.0 %) | 384/384 (100.0 %) | 384/384 (100.0 %) |

Without the flag the eight `eisbench-d` families built on an extended element are unrepresentable by construction (0/24 each); on the eight classical families the default engine scores 180/216.

`top1_identifiable` equals `top1` on both banks: the finite elements are drawn with the corner inside the band.

Run time (`evidence/v0.3/timing.txt`): 72.0 s against 60.4 s on 48 `frozen500` spectra analysed sequentially, **1.19×**.

### 2.2 Per family

| family | `frozen500` v0.2 → v0.3 |
|---|---|
| blocking_c | 29 → 32/32 |
| blocking_cpe | 28 → 29/32 |
| debye | 31 → 32/32 |
| debye2 | 25 → 25/32 |
| gerischer | 30 → 32/32 |
| inductive | 30 → 30/32 |
| inductive_rc | 22 → 30/32 |
| mixed | 23 → 23/32 |
| randles_no_c | 23 → 29/32 |
| randles_w | 10 → 30/32 |
| randles_wo | 29 → 27/32 |
| randles_ws | 31 → 27/32 |
| ws_series | 31 → 31/32 |
| zarc | 28 → 32/32 |
| zarc2 | 22 → 26/32 |
| zarc2_w | 19 → 15/32 |

| family | `eisbench-d` v0.2 → v0.3 → v0.3 extended |
|---|---|
| debye | 23 → 24 → 22/24 |
| inductive_wo | 0 → 7 → 7/24 |
| randles_g | 0 → 24 → 24/24 |
| randles_gf | 0 → 0 → 23/24 |
| randles_gs | 0 → 0 → 23/24 |
| randles_w | 5 → 24 → 24/24 |
| randles_wo | 24 → 23 → 23/24 |
| randles_wog | 0 → 0 → 18/24 |
| randles_ws | 23 → 24 → 24/24 |
| randles_wsg | 0 → 0 → 22/24 |
| randles_wsph | 0 → 0 → 21/24 |
| tline_blocking | 0 → 0 → 18/24 |
| ws_series | 20 → 22 → 22/24 |
| wsg_series | 0 → 0 → 23/24 |
| zarc | 19 → 24 → 24/24 |
| zarc2_wo | 3 → 8 → 8/24 |

### 2.3 Real spectra and seed stability

`evidence/v0.3/real_truth.csv`: 172 real spectra — 108 with a published circuit (72 BatteryDEV cells with the AutoECM label, 8 per circuit; 36 corrosion spectra of the Bayesian sets, 12 per circuit) and 64 without one (8 each from galeotti, leonardi, nrel, mustafa, buchicchio, single-dispersion, wisconsin and realhyfc), each analysed with the seeds 42, 1 and 2. A spectrum is *stable* when the three seeds select the same topology.

| metric | v0.2 | v0.3 |
|---|---|---|
| agreement with the published circuit, mean of 3 seeds | 43.3/108 | 38.3/108 |
| published circuit in the raw Top-5, mean of 3 seeds | 52.3/108 | 52.0/108 |
| answered | 169/172 | 169/172 |
| stable topology across the 3 seeds | 120/172 | 117/172 |
| stable structural class across the 3 seeds | 121/169 | 119/169 |
| mean pairwise seed agreement | 0.781 | 0.758 |

The median relative RMSE of the selected model is the same (0.13 % against 0.14 %); v0.3 returns more `valid` and fewer `qualified` decisions (88/81 against 76/93 at seed 42). On real data v0.3 is slightly *less* in agreement with the published labels and slightly less stable:

- with seed 42, v0.3 loses 5 label matches v0.2 had and gains none; in 3 of the 5 the label model trails the selection by ΔAICc 9.3, 13.4 and 656.5 (an inductance or a CPE the AutoECM label leaves out — a better fit, not a worse one), in one the parsimony window promotes a simpler model over the label (the label is the raw AICc winner), and in one the label's topology is not in the pool under that spelling;
- the instability is the multistart's: in 53 of the 61 spectra that change with the seed, the selected models differ by more than ΔAICc 2 across seeds, i.e. some seeds find a worse optimum. v0.2 has the same mechanism (52 unstable spectra); a richer pool gives the lottery more competitors. Raising the neighbour starts from 64 to 256 recovered 4 of the lost stable spectra (113 → 117).

### 2.4 Comparison with AutoEIS (147 spectra)

The 147 spectra are the first 21 of the seven `frozen500` families AutoEIS 0.0.44 can express (`evidence/v0.3/bank147_truth.csv`, the selection of `scripts/reproduce/native147_engine.py`). The AutoEIS side is the frozen v0.2 evidence (`paper/evidence/autoeis_native_147`, `paper/evidence/harmonized_150`); AutoEIS was not rerun.

| track | engine v0.2 | engine v0.3 | AutoEIS 0.0.44 |
|---|---|---|---|
| native workflow, exact topology | 121/147 | 128/147 | 11/147 |
| harmonized: the 7 shared circuits, each tool's own selection | — | 134/147 | 58/147 |

The paper's harmonized engine figure (49/147) is a different quantity: its harness selected the shared circuit with the lowest relative RMSE, not the engine's decision, which overfits every one-arc spectrum (`debye` 0/21). `eis bench --candidates` ranks the same seven circuits with the engine's own AICc and parsimony policy; the seven circuits carry no diffusion element and the neighbourhood is off with an explicit set, so this is the v0.2 policy measured correctly.

The diffusive families have no AutoEIS counterpart in this comparison: the v0.2 AutoEIS evaluation treats the `W`, `Wo`, `Ws` and `G` families as unsupported (`docs/LIMITATIONS.md`), and no claim is made about AutoEIS on them or on the extended elements.

### 2.5 Regressions on `frozen500`

Three families lose exact Top-1 hits: `zarc2_w` (19 → 15), `randles_ws` (31 → 27) and `randles_wo` (29 → 27). They are ties, not misfits: a CPE whose arc is small against the diffusion element turned into a capacitor (ΔAICc ≈ 2.4, the saved parameter alone — the same move gives `inductive_rc` 22 → 30, where the truth *is* a capacitor), and a weak Warburg tail the data cannot tell from no tail. The diffusion-drop rule that costs two `zarc2_w` spectra fixes eight others (`blocking_c`, `blocking_cpe`, `debye`, `zarc`).

## 3. Limits

- The synthetic banks have uniform 1 % noise; they measure recovery of the
  generating topology, not physical correctness on real cells.
- On real data the gain is not shown: agreement with published labels and
  seed stability are slightly below v0.2 (§2.3). Stability is bounded by
  the multistart, not by the selection policy; a seed-robust optimizer is
  the next lever.
- Ties remain: at 1 % noise a CPE of `n ≈ 0.97` and a capacitor, or a weak
  Warburg tail and no tail, are often within ΔAICc 2. The exact `top1`
  counts such a tie as a miss; the decision's confidence set reports the
  alternatives.
- The diffusion protection is a policy, not a test: spurious and genuine
  diffusion tails contribute 1–7 % of `|Z|` alike, so no contribution
  threshold separates them; the rule uses fitted-model indistinguishability
  instead.
- The AutoEIS side of every comparison is the frozen v0.2 evidence.
