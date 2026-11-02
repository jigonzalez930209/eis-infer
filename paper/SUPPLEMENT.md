# Supporting Information

**Manuscript:** Separating topological, predictive and parametric uncertainty
in automated equivalent-circuit analysis of electrochemical impedance spectra.
**Release:** paper release (repository private during review).

## S1. Reproducibility

| item | value |
| --- | --- |
| toolchain | `rust-toolchain.toml` |
| crate version | `0.2.0` |
| Cargo lock | `Cargo.lock` |
| scientific build | `scripts/build-eval.sh` |
| method | `docs/METHOD.md` |
| data | `docs/DATA.md` |
| reproducibility | `docs/REPRODUCIBILITY.md` |

The evaluation layer is Python; every refit experiment calls the Rust
binary. The per-spectrum reports are regenerable; the aggregate artefacts
and the tables are tracked.

## S2. Datasets and roles

| bank | split | n | circuit truth | frequency band (Hz) | role |
| --- | --- | ---: | --- | --- | --- |
| `batterydev500` | development | 504 | published label | 0.01–2e6 | development-in-library |
| `corrosion-bayesian-sets` | development | 300 | published label | 0.001–2.6e4 | development-in-library |
| `frozen500` | development | 512 | synthetic truth | 0.01–1e6 | synthetic truth |
| `galeotti-lipo` | development | 549 | literature reference | 0.199–5e3 | development, not a label test |
| `leonardi-18650q` | development | 500 | literature reference | 0.1–9.95e3 | development, not a label test |
| `nrel-capacity-eis` | development | 402 | literature reference | 0.005–3.2e4 | development, not a label test |
| `single-dispersion` | development | 202 | literature reference | 1–6.28e6 | development, not a label test |
| `batterydev-all` | internal held-out | 80 | published label | 0.01–2e6 | held-out family |
| `lg3500-cathode-eis` | stability stress test | 72 | none | 0.01–2e6 | 100 × 20 sample |
| `zenodo-21700-eis` | stability stress test | 28 used | none | 0.05–1e4 | 100 × 20 sample |
| `mustafa-lfp` | external unlabeled | 440 | none | 0.01–1e3 | coverage only |
| `buchicchio` | external unlabeled | 80 | none | 0.05–1e3 | coverage only |
| `bronze-conservation` | external unlabeled | 40 | none | 0.01–1e5 | coverage only |
| `realhyfc-pem` | external unlabeled | 30 | none | 0.1–5e3 | coverage only |
| `siox-pdms` | external unlabeled | 13 | none | 0.1–1e5 | coverage only |
| `cobalt-corrosion` | external unlabeled | 13 | none | 0.001–1.26e5 | coverage only |
| `wisconsin-panasonic` | external unlabeled | 20 | none | 0.001–6e3 | coverage only |

Full datasheets: `datasets/banks/*/manifest.json`. Dataset records are cited in the main
text and in the reference list: BatteryDEV/AutoECM [@schaeffer2023], corrosion
[@zhang2024corrosion], Galeotti [@galeotti2023], Leonardi [@leonardi2026],
NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa
[@mustafa2024], Buchicchio [@buchicchio2022], bronze [@bera2026bronze],
RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt
[@yang2026cobalt], Wisconsin/Panasonic [@kollmeyer2018] EIS-GPT
[@eisgpt2026], LG3500 [@kuhn2025lg3500] and Zenodo 21700 [@moertelmaier2025cells21700].

## S3. Outcome schema

Per spectrum: `decision_status`, `answered`, `candidate_exists`,
`selected_model`, `raw_aicc_winner`, `parsimony_moved`,
`reference_available`, `reference_fit_certified`,
`selection_fit_certified`, `label_eligible`, `exact_match`,
`canonical_match`, `class_match`, `response_equivalent`, `identity`,
`dominance_claim`, `historical_clause`,
`certified_reference_dominance`, `uncertified_reference_comparison`,
`outcome_class`, `parameter_identifiable`, `termination_reason`, `stalled`,
`iteration_cap_reached`, `bound_active_count`,
`normal_matrix_condition_indicator`, `selected_relative_rmse`,
`reference_relative_rmse`, `delta_aicc`, `reference_delta_aicc`,
`warnings`.

## S4. Decision and coverage by bank

| bank | n | answered | Qualified | Rejected | coverage | non-identifiable |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `batterydev500` | 504 | 498 | 193 | 6 | 98.8 % | 36.5 % |
| `corrosion-bayesian-sets` | 300 | 298 | 287 | 2 | 99.3 % | 50.3 % |
| `frozen500` | 512 | 512 | 112 | 0 | 100 % | 10.9 % |
| `galeotti-lipo` | 549 | 549 | 341 | 0 | 100 % | 52.8 % |
| `leonardi-18650q` | 500 | 500 | 327 | 0 | 100 % | 55.2 % |
| `nrel-capacity-eis` | 402 | 399 | 378 | 3 | 99.3 % | 93.7 % |
| `single-dispersion` | 202 | 172 | 152 | 30 | 85.1 % | 87.8 % |
| `batterydev-all` | 80 | 80 | 32 | 0 | 100 % | 38.8 % |
| external (7 banks) | 636 | 626 | 207 | 10 | 98.4 % | 30.7 % |

## S5. Hierarchical agreement

| split | answered | exact label | canonical label | class | response-equivalent | certified dominance | inconclusive |
| --- | ---: | --- | --- | --- | --- | --- | ---: |
| development | 2 928 | 52.6 % (688/1 308) | 58.4 % (764/1 308) | 60.5 % (791/1 308) | 49.2 % (1 440/2 928) | 28.1 % (824/2 928) | 585 |
| internal held-out | 80 | 0.0 % (0/80) | 16.2 % (13/80) | 20.0 % (16/80) | 16.2 % (13/80) | 3.8 % (3/80) | 62 |
| external unlabeled | 626 | NA | NA | NA | NA | NA | 0 |

The held-out labels are partly degenerate: 68 % of the three-arc
`RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra
carry a second block below 10 % of the largest resistance. The strict
exact/canonical rates are conservative lower bounds on topological agreement.

## S6. Certified-reference breakdown (BatteryDEV held-out)

| quantity | count |
| --- | ---: |
| total | 80 |
| certified references | 12 |
| uncertified references | 68 |
| response-equivalent among certified | 7 |
| certified dominance among certified | 3 |
| uncertified selected fit among certified | 2 |
| response-equivalent among uncertified | 6 |
| neither among uncertified | 2 |
| inconclusive among uncertified | 60 |
| historical rule | 76/80 (95.0 %) |
| certified positive relation | 16/80 (20.0 %) |
| inconclusive comparisons | 62/80 (77.5 %) |

The CPR counts identity, canonical equivalence, indistinguishability or
certified dominance; only the dominance clause requires both fits to be
certified. The historical rule adds dominance without that certification
filter. It is sensitivity A; the certified rate is a secondary reference
diagnostic under the multimodel scope of this paper. Both are reported together.

### Selection/reference 2 × 2

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 096 | 293 | 318 | 221 |
| held-out | 9 | 49 | 3 | 19 |

The development cells sum to 2 928 answered; the held-out cells to 80. The
41 development abstentions are `unknown`, not `failed`, and are outside the
table. The dominant held-out cell is certified selection with an uncertified
reference (49/80).

## S7. Threshold curves

Every cell in these two curves uses the fixed denominator of the split:
development 2 928 answered spectra with a reference; held-out 80. The curves
are recomputations from the stored reports, not refits. The frozen grid is
`paper/evidence/reevaluation/thresholds/thresholds.json`. The RMSE-floor
curve recomputes the historical functional rate (stored values: held-out
78/80, development 2 849/2 928) with the noise allowance of the dominance
clause set to zero, so its plateau equals the stored functional rate and its
0.1 row (held-out 78/80, 97.5 %; development 2 847/2 928, 97.2 %) is a
sensitivity value. The main text and S6 report the stored historical clause
rate (held-out 76/80, 95.0 %; development 2 872/2 969, 96.7 %, over all
reports). The two are different stored quantities with different denominators,
not different data, and neither is the certified positive relation.

| RMSE floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 80.2 % | 67.3 % | 96.2 % | 20.0 % |
| 0.01 | 88.4 % | 73.0 % | 96.2 % | 20.0 % |
| 0.02 | 89.8 % | 73.6 % | 96.2 % | 20.0 % |
| 0.03 | 93.3 % | 76.1 % | 97.5 % | 20.0 % |
| 0.05 | 95.7 % | 76.9 % | 97.5 % | 20.0 % |
| 0.075 | 96.3 % | 77.2 % | 97.5 % | 20.0 % |
| 0.1 | 97.2 % | 77.3 % | 97.5 % | 20.0 % |
| 0.15 | 97.3 % | 77.3 % | 97.5 % | 20.0 % |
| 0.2 | 97.3 % | 77.3 % | 97.5 % | 20.0 % |

| AICc window | development same top-1 | canonical | class | held-out same top-1 |
| ---: | --- | --- | --- | --- |
| 0 | 87.8 % | 49.3 % | 52.8 % | 97.5 % |
| 2 | 91.8 % | 54.4 % | 57.0 % | 97.5 % |
| 4 | 94.7 % | 56.3 % | 58.7 % | 98.8 % |
| 6 | 97.4 % | 57.3 % | 59.4 % | 98.8 % |
| 8 | 100 % | 58.4 % | 60.5 % | 100 % |
| 10 | 98.1 % | 58.9 % | 60.7 % | 100 % |
| 16 | 91.4 % | 59.0 % | 60.8 % | 100 % |

## S8. Identifiability pilot

100 spectra, 50 bootstrap samples, 21 profile points.

| criterion | local warns / criterion positive | local silent / positive | local warns / negative | local silent / negative |
| --- | ---: | ---: | ---: | ---: |
| profile flatness | 3 | 6 | 45 | 46 |
| bootstrap instability | 13 | 1 | 35 | 51 |

Profile flatness: sensitivity 33.3 % (3/9), specificity 50.5 % (46/91).
Bootstrap instability: sensitivity 92.9 % (13/14), specificity 59.3 %
(51/86). The warning is a sensitive screen for bootstrap instability, not a
profile-likelihood test.

The 150-spectrum per-model campaign in the main text is a separate screening
campaign at 128 starts, 20 bootstrap samples and 11 profile points (final table 8, `paper/tables/final/table08_identifiability.md`);
the 100-spectrum pilot above uses 50 samples and 21 points. The two campaigns
are not pooled.

## S9. Internal baselines

| baseline | split | coverage | canonical | CPR |
| --- | --- | --- | --- | --- |
| B0 fixed model | development | 100 % | 10.0 % (132/1 316) | - |
| B6 pure AICc | development | 98.6 % | 49.3 % (649/1 316) | - |
| B7 no abstention | development | 100 % | 58.4 % (768/1 316) | 77.1 % |
| B8 production | development | 98.6 % | 58.4 % (764/1 308) | 77.3 % |
| B1 one start/no structural | development screen | 100 % | 36.4 % (4/11) | 50.0 % |
| B2 1 024 starts/no structural | development screen | 100 % | 54.5 % (6/11) | 70.0 % |
| B5 full pipeline | development screen | 100 % | 54.5 % (6/11) | 65.0 % |
| B1/B2/B5 | development, 140 spectra | 99.3/100/100 % | 41.7/51.7/51.7 % | 35.0/74.3/74.3 % |
| B1/B2/B5 | held-out full | 92.5/100/100 % | 3.8/7.5/16.2 % | 3.8/12.5/20.0 % |

B0, B6 and B7 are scored over the 1 316 label-eligible development spectra,
which are the 1 308 answered ones plus 8 labelled spectra on which production
abstains (`paper/evidence/reevaluation/outcomes.csv`); B8 is scored over the
1 308 answered. The development-screen rows use 20 spectra per split; the held-out rows use the
full 80-spectrum front. The exact numerators and
denominators are in `paper/evidence/internal_baselines/refit/summary.json`
and `refit_holdout/summary.json`.

## S10. Robustness

| experiment | sample | result |
| --- | --- | --- |
| multistart 16→1 024 | 20 spectra | best objective reached on 26, 37, 37, 50, 60, 80, 100 % |
| seed 42 + 1–10 | 100 `batterydev500` spectra | same top-1 on 25/100; same class on 34/100; seed 42 best on 10/100; quadrants 22/3/64/11 stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median 1.6e-9, p95 1.6e-7, max 4.9e-4 on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 19/30; CPR 8/20 → 5/20 |

The multistart, weighting and Jacobian summaries are in
`paper/evidence/robustness/`; the seed quadrants are in
`paper/evidence/robustness/seeds/quadrants.json`.

Stability has three views: exact selected circuit 25/100, canonical topology
32/100 and class 34/100 on the 100-spectrum `batterydev500` panel. The class
view uses the engine class token with the additive series resistance and
inductance removed (`class_key`), so a canonically equal pair is always in the
same class and the three counts are nested. Compared as emitted, the token gave
29/100, which was below the canonical count because of that series resistance;
the count was recomputed from the per-run rows in
`paper/evidence/robustness/seeds/results.jsonl`
(`scripts/reproduce/class_agreement.py`). In the DRT ablation the stored
`selected_class` column held the circuit expression, so the published class
agreement (210/304) equalled the exact agreement; the structural class gives
231/304 against 221/304 canonical and 210/304 exact. Seven
transitions are alias-only and 68 are genuinely topology-unstable. The selected
pools contain 20 alias reductions; the separate candidate-pool audit counts
104 aliases. Seed 42 is the best objective on 10/100, with median rank 6 and
median relative regret 0.342. Median topology entropy is 0.655 and median modal
margin is 0.455.

Two further samples separate the population estimate from the stress test.
The 300-spectrum, 11-seed, 15-bank design gives 53.0 % canonical Top-1
stability, 13.3 % raw Top-5 stability and median Jaccard 0.667; the 150-spectrum
replication gives 54.0 %, 16.7 % and 0.667. The 100-spectrum × 20-seed battery
campaign gives {{R-STAB-20-TOP1}} production Top-1 stability, {{R-STAB-20-RAW-TOP5}} raw Top-5 stability,
{{R-STAB-20-PROD-TOP5}} production Top-5 stability, median raw Jaccard 0.846 and median
production Jaccard 0.907. The three samples are not pooled: the design sample
is the population estimate, the 100 × 20 campaign is a two-source battery stress test,
and the `batterydev500` panel is deliberately enriched in hard cases.

The parsimony window is 8. Disabling the diffusion protection changes
377/2928 development selections. On the 1 308 label-eligible answered
development spectra (canonical and class agreement need a published label),
canonical agreement rises from {{R-PARSIMONY-CANONICAL-ON}} to
{{R-PARSIMONY-CANONICAL-OFF}} and class agreement from
{{R-PARSIMONY-CLASS-ON}} to {{R-PARSIMONY-CLASS-OFF}}; on all 2 928 answered
spectra the diffusion-containing selection rate rises from
{{R-PARSIMONY-DIFFUSION-ON}} to {{R-PARSIMONY-DIFFUSION-OFF}}. Held-out window-8 selections are unchanged. The protection is
a declared policy trade, not an optimum.

## S11. Frequency holdout

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | 100.0 % (24/24) | 4.51e-3 |
| block | 79.2 % (19/24) | 1.24e-3 |
| high tail | 100 % (24/24) | 3.67e-2 |
| low tail | 100 % (24/24) | 2.40e-2 |
| random 1–5 | 75.0–95.8 % | 1.14e-3–2.95e-3 |

Each scheme attempted 24 spectra; the per-spectrum errors are in
`paper/evidence/frequency_holdout/per_spectrum.csv` and the summary is
`paper/evidence/frequency_holdout/summary.json`. On the same 216 runs,
production parsimony and the raw AICc winner disagree on 18 selections;
production median relative RMSE is 3.08e-3 (198 evaluated) and the AICc
winner 4.12e-3 (216 evaluated). The two extrapolation tails are unchanged;
the interpolation splits are the most sensitive to the fit-matching convention.
The comparison is descriptive, not a leaderboard, and does not change the selector.

## S12. External tools

The controls use `impedance.py` [@murbach2020], `pyimpspec`
[@yrjana2022pyimpspec] and AutoEIS [@zhang2023autoeis; @sadeghi2025autoeis].
The comparison summaries are in `paper/evidence/external_controls/`.
`impedance.py` same-topology audit, 48 synthetic spectra: median relative
RSS 3.111e-5 both sides, median Lin-KK 0.0040 both sides, median parameter
recovery 0.0055. AutoEIS 0.0.44 same-topology audit, 21 synthetic spectra:
median relative RMSE 5.59e-3 (AutoEIS) and 5.45e-3 (EIS-Infer oracle), median
parameter recovery 3.84e-3, 21/21 converged. The harmonized candidate
set (seven shared circuits drawn from seven `frozen500` families) is
reported once, on 147 spectra, further below. AutoEIS native
workflow on 6 spectra, reduced budget: 6/6 produced a candidate, canonical
top-1 1/6, class top-1 2/6, median relative RMSE 3.46e-2, median 61.7 s.
A one-spectrum check at the default per-iteration hyperparameters found the
generating topology with RMSE 5.49e-3 in 56 s (one iteration).
`pyimpspec` 5.2.0 provides the equation-level control: 160/160 vectors
(20 per element, 60 frequencies) agree within 1.53e-15 maximum relative
complex error at a tolerance of 1e-6, and 480/480 same-topology fits succeed
with median relative RMSE 5.69e-3, median relative RSS 3.23e-5 and median
parameter recovery 5.92e-4. On the 147 harmonized spectra the top-1 agreement is 69/147, the
generating truth is recovered on 49/147 (EIS-Infer) vs 58/147 (AutoEIS), and
the median selected relative RMSE is 5.46e-3 vs 5.77e-3. The shared set holds
only seven simple topologies (blocking, one-arc and two-arc) drawn from the same families
that the EIS-Infer library contains, so this track tests ranking among given
candidates and not circuit discovery. The native workflow at 147 supported-family
spectra answered 147/147 (EIS-Infer) vs 109/147 (AutoEIS), with canonical truth
121/147 vs 11/147; the 14-spectrum equal-CPU subset answered 14/14 vs 2/14 at
60 CPU-s per process.

`perform_full_analysis` is not implemented in 0.0.44; the step-by-step path
is used and the budget reduction is declared.

## S13. Expert panel

No expert annotation was collected. The bank, workbook, protocol and scorer
are shipped; the absence is a principal limitation and no expert number is
used.

## S14. Reproduce

The public release ships the exact spectra, labels, manifests and aggregate
evidence. The public gates are:

```bash
cargo build --release -p eis-pipeline --bin eis
make smoke
make check
python3 scripts/reproduce/run_campaign.py \
  --campaign datasets/campaigns/sealed_final_test --limit 2 --mode quick --starts 32
```

The full evaluation layer is in `scripts/evaluation/`; it expects a local
`paper-evaluation/` tree of per-spectrum reports and normalised tables. The
working-archive commands are kept for audit:

```bash
python3 scripts/evaluation/run.py all
python3 scripts/evaluation/tables.py --write
python3 scripts/evaluation/sensitivity.py --write
python3 -m scripts.evaluation.denominators --write
python3 scripts/evaluation/audit.py
python3 scripts/reproduce/run_campaign.py --campaign datasets/banks/batterydev500 --mode full
```

The public paper audit is `make check`; the capsule writes the twelve
artefacts for three spectra. The denominator audit is 9/9 in
`paper/audits/DENOMINATORS.md`; the full claim/consistency suites are part of
the evaluation layer.

## S15. Grammar, canonicalisation and aliases

The circuit DSL is a series/parallel expression grammar with `p(a,b)` for a
parallel group and element codes `R`, `C`, `L`, `CPE`, `W`, `Wo`, `Ws`
and `G`. Commutative children are sorted before comparison and numeric
instance labels are dropped. The canonical signature groups equivalent
spellings; it is not a claim of physical equivalence.

The seed campaign shows 25/100 exact stability, 32/100 canonical stability
and 34/100 class stability (see S10). Seven transitions disappear under
canonicalisation and 68 remain genuine topology changes. The candidate-pool
audit counts 104 aliases across 100 spectra; the selected pools contain 20.
Aliases are reported, not hidden.

## S16. Diagnostic consensus

The four diagnostic selectors are modal topology, best observed objective,
median AICc by topology and frequency prediction. Their agreement with seed
42, median relative RMSE and complexity are in
the stability evidence under `paper/evidence/`. None is a production
policy. The independent stability-confirmation set does not exist; the
consensus thresholds remain provisional.

## S17. Evaluation history

Every set is reported with its denominator; corrected set A and the
diagnostic replay are negative evidence and are never pooled with the promotion
sets. The first confirmation, corrected set A, corrected set B and the sealed
final test are pairwise disjoint by construction; the manifests in
`paper/manifests/` record the exclusions.

| set | coverage | median train-only relative RMSE | Top-1 / Top-5 truth | structural insufficiencies | verdict |
| --- | --- | --- | --- | --- | --- |
| First confirmation (150) | {{R-FIRST-COVERAGE}} | {{R-FIRST-RMSE}} | - / {{R-FIRST-TOP5}} | - | NO-GO |
| Diagnostic replay (150) | {{R-REPLAY-COVERAGE}} | {{R-REPLAY-RMSE}} | - / - | - | not promotional |
| Corrected set A (150) | {{R-CORR1-COVERAGE}} | {{R-CORR1-RMSE}} | - / - | {{R-CORR1-TRAIN}} | NO-GO |
| Corrected set B (150) | {{R-CORR2-COVERAGE}} | {{R-CORR2-RMSE}} | {{R-CORR2-TOP1}} / {{R-CORR2-TOP5}} | {{R-CORR2-TRAIN}} | GO |
| Sealed final test (100) | {{R-FINAL-COVERAGE}} | {{R-FINAL-RMSE}} | - / {{R-FINAL-TOP5}} | {{R-FINAL-TRAIN}} | GO |

MRR of corrected set B: {{R-CORR2-MRR}}. The corrected Top-k endpoints are
secondary because the labelled denominators are 10 and 6 spectra.

### State distribution in the closed sets

| state | first confirmation | replays | corrected A | corrected B | final test |
| --- | ---: | ---: | ---: | ---: | ---: |
| `TopologyDependent` | 65 | 66 | 22 | 49 | 32 |
| `PredictionUnstable` | 27 | 40 | 32 | 45 | 33 |
| `ParametersNotIdentifiable` | 30 | 36 | 25 | 44 | 27 |
| `LibraryInsufficient` | 4 | 4 | 3 | 6 | 3 |
| `TrainSubsetInsufficient` | 0 | 0 | 68 | 5 | 4 |
| `PredictivelyEquivalent` | 4 | 4 | 0 | 1 | 1 |
| `DataInvalid` | 20 | 0 | 0 | 0 | 0 |
| `StableSelection` | 0 | 0 | 0 | 0 | 0 |
| `AmbiguousSelection` | 0 | 0 | 0 | 0 | 0 |
| `NoConsensus` | 0 | 0 | 0 | 0 | 0 |
| `OptimizationUnresolved` | 0 | 0 | 0 | 0 | 0 |

The table sums to the full sample in each column (150, 150, 150, 150 and 100).
`StableSelection` is the last branch of the per-spectrum decision. Every
spectrum of the closed sets is assigned an earlier state, and the confirmation
runs use one seed, so the zero is a consequence of the decision order and not
evidence that no spectrum is stable (main text, Results: confirmation and final
test). The cross-seed consensus rule is separate and was not evaluated on these
sets.
Coverage is an answered-spectrum count; it is not a count of stable selections.
A spectrum is unanswered when its training subset is structurally insufficient
or its graduated decision is `Rejected`: in corrected set B the six unanswered
spectra are the five `TrainSubsetInsufficient` and one rejected
`LibraryInsufficient` (`coating-0026`), and in the final test the four
`TrainSubsetInsufficient`.
The state table is a descriptive re-read of the stored confirmation reports; the
raw-AICc Top-5 is used for the stability and identifiability layers, and the
state counts are not a second confirmation.

## S18. Equations and implementation anchors

Frequencies are in Hz and the angular frequency is $\omega = 2\pi f$; the
capacitive convention is $Z'' < 0$.

| element | impedance |
| --- | --- |
| resistance | $Z_R = R$ |
| capacitance | $Z_C = 1/(j\omega C)$ |
| inductance | $Z_L = j\omega L$ |
| CPE | $Z_{CPE} = 1/(Q(j\omega)^\alpha)$, $0 < \alpha \le 1$ |
| semi-infinite Warburg (W) | $Z_W = (1 - j)\,\sigma/\sqrt{\omega}$ |
| finite Warburg, open (Wo) | $Z_{Wo} = R\coth(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ |
| finite Warburg, short (Ws) | $Z_{Ws} = R\tanh(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ |
| Gerischer (G) | $Z_G = R/\sqrt{1 + j\omega\tau}$ |

The extended distributed elements are opt-in (`extended_diffusion`); with
$x = (j\omega\tau)^{\phi}$:

| element | impedance | special cases |
| --- | --- | --- |
| anomalous finite Warburg, reflective (Wog) | $Z = R\coth(x)/x$ | $\phi = 1/2$ is Wo; the blocking transmission line with a CPE interface of exponent $2\phi$ |
| anomalous finite Warburg, transmissive (Wsg) | $Z = R\tanh(x)/x$ | $\phi = 1/2$ is Ws |
| fractal Gerischer (Gf) | $Z = R/(1 + j\omega\tau)^{\alpha}$, $\alpha \le 0.95$ | $\alpha = 1/2$ is G; $\alpha = 1$ would be a parallel RC |
| finite-length Gerischer (Gs) | $Z = R/\left(s\tanh(\phi s)\right)$, $s = \sqrt{1 + j\omega\tau}$ | $\phi \to \infty$ is G |
| bounded spherical diffusion (Wsph) | $Z = R\tanh(y)/(y - \tanh y)$, $y = \sqrt{j\omega\tau}$ | low frequency: $C = \tau/(3R)$ in series with $R/5$ |

Every distributed element tends to $R/x$ far above its corner (a Warburg for
$\phi = 1/2$, a CPE of exponent $\phi$ otherwise); the transmissive ones tend
to a resistance and the reflective ones to a capacitance below it. The analytic
gradients are checked against central differences
(`crates/eis-core/tests/derivative.rs`) and the identities above are tests
(`crates/eis-core/tests/diffusion.rs`).

Series and parallel composition: $Z_{series} = \sum_i Z_i$ and
$Z_{parallel}^{-1} = \sum_i Z_i^{-1}$.

The fit minimises the weighted complex residual sum of squares. With the
production modulus weighting $w_i = 1/|Z_i^{obs}|$ this is Eqs. (3)-(4) of the
main text,

$$
\mathrm{RSS} = \sum_{i=1}^{n} w_i^2 \left| Z_i^{obs} - Z_i^{model}(\theta) \right|^2
= \sum_{i=1}^{n} \frac{\left| Z_i^{obs} - Z_i^{model}(\theta) \right|^2}{\left| Z_i^{obs} \right|^2} ,
$$

and the information criteria below use this weighted RSS. Unit weighting
($w_i = 1$) is available in the engine and used only in the weighting
sensitivity analysis (S10).

and the relative RMSE reported for the held-out points is

$$
\mathrm{RMSE}_{rel} =
\sqrt{ \frac{1}{n} \sum_{i=1}^{n}
\frac{\left| Z_i^{obs} - Z_i^{pred} \right|^2}{\left| Z_i^{obs} \right|^2} } ,
$$

which normalises each point by its own magnitude
(`test_relative_rmse` in `crates/eis-pipeline/src/pipeline/split.rs`); it is not
$\sqrt{\sum|\Delta|^2/\sum|Z|^2}$.

Information criteria use the scalar observation count $n = 2N$ (two real
residuals per complex frequency) and the free parameter count $k$:

$$
\mathrm{AIC} = n \ln(\mathrm{RSS}/n) + 2k, \qquad
\mathrm{AIC}_c = \mathrm{AIC} + \frac{2k(k+1)}{n-k-1}, \qquad
\mathrm{BIC} = n \ln(\mathrm{RSS}/n) + k \ln n ,
$$

with $n-k-1 > 0$ required for AICc
(`crates/eis-fit/src/stats.rs`). Relative support inside the candidate set is
$\Delta_i = \mathrm{IC}_i - \mathrm{IC}_{min}$ and
$w_i = e^{-\Delta_i/2} / \sum_j e^{-\Delta_j/2}$; the weights are conditional on
the candidate set and are not the probability of a physical circuit.

Top-5 set agreement is the Jaccard index $J(A,B) = |A \cap B| / |A \cup B|$;
the seed-vote entropy is $H = -\sum_m p_m \ln p_m$ with
$H_{norm} = H/\ln M$, and the modal margin is $p_{(1)} - p_{(2)}$. Coverage is
the number of spectra with a valid final decision over all spectra;
$\mathrm{TopKRecall} = N_{eligible}^{-1} \sum_i \mathbf{1}\{y_i \in
\mathcal{T}_{i,K}\}$ and $\mathrm{MRR} = N_{eligible}^{-1} \sum_i 1/\mathrm{rank}_i$
over eligible labelled spectra.

The raw AICc Top-5 prediction envelope is defined per held-out frequency by the minimum
and maximum of the complex predictions of the raw AICc Top-5 models; the relative
spread is that range divided by the median prediction at the same frequency.
It is a disagreement envelope, not a probabilistic interval.

Profile likelihood for parameter $j$ is
$\mathrm{PL}_j(\theta_j) = \min_{\theta_{-j}} \mathrm{RSS}(\theta_j,
\theta_{-j})$, evaluated on the frozen grid and classified as open or closed
against the model RSS plus the configured threshold.

The DRT representation is
$Z(\omega) = R_\infty + \int \gamma(\ln\tau)/(1+j\omega\tau)\,d\ln\tau$ with
$R_p = \int \gamma(\ln\tau)\,d\ln\tau$; TR-NNLS with L-curve regularisation is
used for candidate generation only. The external Wo/Ws mapping applied in the
comparator is $Y = \tau/R^2$ and $B = \tau$.

## References

1. E. Barsoukov and J. R. Macdonald (Eds.), *Impedance Spectroscopy: Theory, Experiment, and Applications*, Wiley, Hoboken, 2nd ed., 2005.
2. S. Wang, J. Zhang, O. Gharbi, V. Vivier, M. Gao, and M. E. Orazem, *Electrochemical impedance spectroscopy*, Nature Reviews Methods Primers, 1, 41, 2021. doi:10.1038/s43586-021-00039-w.
3. B. A. Boukamp, *A nonlinear least squares fit procedure for analysis of immittance data of electrochemical systems*, Solid State Ionics, 20, 31-44, 1986. doi:10.1016/0167-2738(86)90031-7.
4. M. D. Murbach, B. Gerwe, N. Dawson-Elli, and L.-k. Tsui, *impedance.py: a Python package for electrochemical impedance analysis*, Journal of Open Source Software, 5, 2349, 2020. doi:10.21105/joss.02349.
5. V. Yrjänä, *pyimpspec: a Python package for electrochemical impedance spectroscopy*, Zenodo, 2022. doi:10.5281/zenodo.7436137.
6. R. Zhang, R. Black, D. Sur, P. Karimi, K. Li, B. DeCost, J. R. Scully, and J. Hattrick-Simpers, *AutoEIS: automated Bayesian model selection and analysis for electrochemical impedance spectroscopy*, Journal of The Electrochemical Society, 170, 086502, 2023. doi:10.1149/1945-7111/aceab2.
7. M. A. Sadeghi, R. Zhang, and J. Hattrick-Simpers, *AutoEIS: automated equivalent circuit modeling from electrochemical impedance spectroscopy data using statistical machine learning*, Journal of Open Source Software, 10, 6256, 2025. doi:10.21105/joss.06256.
8. E. B. Wilson, *Probable inference, the law of succession, and statistical inference*, Journal of the American Statistical Association, 22, 209-212, 1927. doi:10.1080/01621459.1927.10502953.
9. J. Schaeffer, P. Gasper, E. Garcia-Tamayo, R. Gasper, M. Adachi, J. P. Gaviria-Cardona, S. Montoya-Bedoya, A. Bhutani, A. Schiek, R. Goodall, R. Findeisen, R. D. Braatz, and S. Engelke, *Machine learning benchmarks for the classification of equivalent circuit models from electrochemical impedance spectra*, Journal of The Electrochemical Society, 170, 060512, 2023. doi:10.1149/1945-7111/acd8fb.
10. R. Zhang and J. Hattrick-Simpers, *Dataset for assessment of commonly used equivalent circuit models for corrosion analysis and frequency reduction analysis*, Zenodo, 2024. doi:10.5281/zenodo.13351508.
11. M. Galeotti, L. Cinà, C. Giammanco, A. Di Carlo, F. Santoni, A. De Angelis, A. Moschitta, and P. Carbone, *LiPo batteries dataset: capacity, electrochemical impedance spectra, and fit of equivalent circuit model at various states-of-charge and states-of-health*, Data in Brief, 50, 109561, 2023. doi:10.1016/j.dib.2023.109561. Dataset: doi:10.17632/stcppt2r68.1.
12. S. G. Leonardi, G. Lucà Trombetta, G. Musicò, D. Aloisio, G. Brunaccini, and F. Sergi, *Lithium-ion cells EIS dataset with fitting and degradation modes*, Mendeley Data, 2026. doi:10.17632/g7ncmhrcrz.2.
13. P. Gasper, A. Schiek, K. Smith, Y. Shimonishi, and S. Yoshida, *Predicting battery capacity from impedance at varying temperature and state of charge using machine learning*, Cell Reports Physical Science, 3, 101184, 2022. doi:10.1016/j.xcrp.2022.101184.
14. A. H. Dell'Osa, N. Y. Bravo, and T. Villanueva Jousset, *Single dispersion EIS measurements: a compilation*, Zenodo, 2025. doi:10.5281/zenodo.15795175.
15. H. Mustafa, C. Bourelly, M. Vitelli, F. Milano, M. Molinara, and L. Ferrigno, *SoC estimation on Li-ion batteries: a new EIS-based dataset for data-driven applications*, Data in Brief, 57, 110947, 2024. doi:10.1016/j.dib.2024.110947. Dataset: doi:10.17632/cb887gkmxw.2.
16. E. Buchicchio, A. De Angelis, F. Santoni, P. Carbone, F. Bianconi, and F. Smeraldi, *Dataset on broadband electrochemical impedance spectroscopy of lithium-ion batteries for different values of the state-of-charge*, Data in Brief, 45, 108589, 2022. doi:10.1016/j.dib.2022.108589. Dataset: doi:10.17632/mbv3bx847g.3.
17. I. Bera and S. Martinez, *Data-driven classification of barrier levels of conservation coatings on bronze from an EIS dataset before and after three years of urban atmospheric exposure*, Mendeley Data, 2026. doi:10.17632/tkdg8wvw4h.1.
18. E. Fensterle, F. Rabsahl, J. Hunger, F. Wilhelm, J. Scholta, and M. Hölzle, *Spatially resolved current density and electrochemical impedance spectroscopy in PEM fuel cells*, Zenodo, 2026. doi:10.5281/zenodo.19068126.
19. T. Prüßner, *Atmospheric corrosion protection of LPBF manufactured AlSi10Mg by combining SiOx-CVD and PDMS grafting*, Zenodo, 2026. doi:10.5281/zenodo.18494794.
20. S. Yang, B. Liu, W. Yang, and H. Tan, *Corrosion and electrolysis mechanisms of elemental cobalt in NaCl solution*, ACS Omega, 11, 16946-16959, 2026. doi:10.1021/acsomega.6c01299.
21. P. Kollmeyer, *Panasonic 18650PF Li-ion battery data*, Mendeley Data, 2018. doi:10.17632/wykht8y7tg.1.
22. J. Sun, W. Zhang, Q. Zhao, Q. Gu, and C. Liu, *EIS-GPT: Transformer-based generation of equivalent circuit for electrochemical impedance spectroscopy*, Zenodo, 2026. doi:10.5281/zenodo.19994257.
23. Y. Kuhn, B. Rana, M. Philipp, C. Schmitt, R. Scipioni, E. Flores, D. Kopljar, S. Clark, A. Latz, and B. Horstmann, *INR18650-LG-3500-MJ1 Cathode EIS Raw Data*, Zenodo, 2025. doi:10.5281/zenodo.15536917.
24. M. Moertelmaier, M. Kasper, and S. Clark, *EIS data of 54 21700 cells*, Zenodo, 2025. doi:10.5281/zenodo.15422339.
25. B. A. Boukamp, *A linear Kronig-Kramers transform test for immittance data validation*, Journal of The Electrochemical Society, 142, 1885-1894, 1995. doi:10.1149/1.2044210.
26. M. Schönleber, D. Klotz, and E. Ivers-Tiffée, *A method for improving the robustness of linear Kramers-Kronig validity tests*, Electrochimica Acta, 131, 20-27, 2014. doi:10.1016/j.electacta.2014.01.034.
27. M. Saccoccio, T. H. Wan, C. Chen, and F. Ciucci, *Optimal regularization in distribution of relaxation times applied to electrochemical impedance spectroscopy: ridge and lasso regression methods*, Electrochimica Acta, 147, 470-482, 2014. doi:10.1016/j.electacta.2014.09.058.
28. T. H. Wan, M. Saccoccio, C. Chen, and F. Ciucci, *Influence of the discretization methods on the distribution of relaxation times inversion in electrochemical impedance spectroscopy*, Electrochimica Acta, 184, 483-499, 2015. doi:10.1016/j.electacta.2015.09.002.
29. F. Ciucci, *Modeling electrochemical impedance spectroscopy*, Current Opinion in Electrochemistry, 13, 132-139, 2019. doi:10.1016/j.coelec.2018.12.005.
30. D. W. Marquardt, *An algorithm for least-squares estimation of nonlinear parameters*, Journal of the Society for Industrial and Applied Mathematics, 11, 431-441, 1963. doi:10.1137/0111030.
31. H. Akaike, *A new look at the statistical model identification*, IEEE Transactions on Automatic Control, 19, 716-723, 1974. doi:10.1109/TAC.1974.1100705.
32. C. M. Hurvich and C.-L. Tsai, *Regression and time series model selection in small samples*, Biometrika, 76, 297-307, 1989. doi:10.1093/biomet/76.2.297.
33. K. P. Burnham and D. R. Anderson, *Model Selection and Multimodel Inference: A Practical Information-Theoretic Approach*, Springer, New York, 2nd ed., 2002.
34. A. Raue, C. Kreutz, T. Maiwald, J. Bachmann, M. Schilling, U. Klingmüller, and J. Timmer, *Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood*, Bioinformatics, 25, 1923-1929, 2009. doi:10.1093/bioinformatics/btp358.
35. B. Efron, *Bootstrap methods: another look at the jackknife*, The Annals of Statistics, 7, 1-26, 1979. doi:10.1214/aos/1176344552.

