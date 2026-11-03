# Supporting Information

**Manuscript:** Separating topological, predictive and parametric uncertainty
in automated equivalent-circuit analysis of electrochemical impedance spectra.

## S1. Reproducibility

| item | value |
| --- | --- |
| toolchain | `rust-toolchain.toml` |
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

Full datasheets: `datasets/banks/*/manifest.json`. All spectra are archived, normalised and
with their provenance, in the public corpus [@gonzalez2026corpus]. The source dataset records are cited in the main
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
| `batterydev500` | 504 | 499 | 167 | 5 | 99.0 % | 30.3 % |
| `corrosion-bayesian-sets` | 299 | 298 | 287 | 1 | 99.7 % | 50.7 % |
| `frozen500` | 512 | 512 | 102 | 0 | 100 % | 3.1 % |
| `galeotti-lipo` | 549 | 549 | 225 | 0 | 100 % | 29.7 % |
| `leonardi-18650q` | 500 | 500 | 183 | 0 | 100 % | 17.8 % |
| `nrel-capacity-eis` | 402 | 398 | 179 | 4 | 99.0 % | 36.7 % |
| `single-dispersion` | 196 | 172 | 78 | 24 | 87.8 % | 44.2 % |
| `batterydev-all` | 80 | 80 | 24 | 0 | 100 % | 23.8 % |
| external (7 banks) | 629 | 626 | 208 | 3 | 99.5 % | 29.9 % |

Fourteen bank spectra without a stored run configuration (one `corrosion-bayesian-sets`, six
`single-dispersion` and seven external) are not analysed and are outside every count.

## S5. Hierarchical agreement

| split | answered | exact label | canonical label | class | response-equivalent | certified dominance | inconclusive |
| --- | ---: | --- | --- | --- | --- | --- | ---: |
| development | 2 928 | 53.9 % (706/1 309) | 60.7 % (794/1 309) | 63.9 % (836/1 309) | 50.6 % (1 482/2 928) | 33.9 % (992/2 928) | 417 |
| internal held-out | 80 | 0.0 % (0/80) | 30.0 % (24/80) | 43.8 % (35/80) | 30.0 % (24/80) | 2.5 % (2/80) | 53 |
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
| response-equivalent among certified | 5 |
| certified dominance among certified | 2 |
| uncertified selected fit among certified | 4 |
| neither among certified | 1 |
| response-equivalent among uncertified | 19 |
| inconclusive among uncertified | 49 |
| historical rule | 79/80 (98.8 %) |
| certified positive relation | 26/80 (32.5 %) |
| inconclusive comparisons | 53/80 (66.2 %) |

The CPR counts identity, canonical equivalence, indistinguishability or
certified dominance; only the dominance clause requires both fits to be
certified. The historical rule adds dominance without that certification
filter. It is sensitivity A; the certified rate is a secondary reference
diagnostic under the multimodel scope of this paper. Both are reported together.

### Selection/reference 2 × 2

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 278 | 344 | 127 | 179 |
| held-out | 4 | 37 | 8 | 31 |

The development cells sum to 2 928 answered; the held-out cells to 80. The
34 development abstentions are `unknown`, not `failed`, and are outside the
table. The dominant held-out cell is certified selection with an uncertified
reference (37/80).

## S7. Threshold curves

Every cell in these two curves uses the fixed denominator of the split:
development 2 928 answered spectra with a reference; held-out 80. The curves
are recomputations from the stored reports, not refits. The frozen grid is
`paper/evidence/reevaluation/thresholds/thresholds.json`. The RMSE-floor
curve recomputes the historical functional rate with the noise allowance of the
dominance clause set to zero, so its 0.1 row (held-out 79/80, 98.8 %;
development 2 887/2 928, 98.6 %) is a sensitivity value. The main text and S6
report the stored historical clause rate (held-out 79/80, 98.8 %; development
2 904/2 962, 98.0 %, over all reports). The two are different stored quantities
with different denominators, not different data, and neither is the certified
positive relation.

| RMSE floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 81.6 % | 72.8 % | 98.8 % | 32.5 % |
| 0.01 | 89.2 % | 79.2 % | 98.8 % | 32.5 % |
| 0.02 | 90.6 % | 79.9 % | 98.8 % | 32.5 % |
| 0.03 | 94.4 % | 82.7 % | 98.8 % | 32.5 % |
| 0.05 | 96.6 % | 83.8 % | 98.8 % | 32.5 % |
| 0.075 | 97.5 % | 84.3 % | 98.8 % | 32.5 % |
| 0.1 | 98.6 % | 84.5 % | 98.8 % | 32.5 % |
| 0.15 | 98.7 % | 84.5 % | 98.8 % | 32.5 % |
| 0.2 | 98.7 % | 84.5 % | 98.8 % | 32.5 % |

The window curve re-ranks the stored candidates with the AICc window and the strict rule that never
promotes a candidate with fewer diffusion elements than the AICc leader. Production uses the
reproduction test of Section 2.6 instead, so the window-8 row is not identical to production.

| AICc window | development same top-1 | canonical | class | held-out same top-1 |
| ---: | --- | --- | --- | --- |
| 0 | 80.3 % | 49.1 % | 54.4 % | 92.5 % |
| 2 | 83.8 % | 53.9 % | 57.8 % | 95.0 % |
| 4 | 86.6 % | 56.5 % | 60.0 % | 96.2 % |
| 6 | 89.0 % | 57.7 % | 61.2 % | 97.5 % |
| 8 | 90.8 % | 58.8 % | 62.0 % | 100 % |
| 10 | 89.5 % | 59.7 % | 62.9 % | 100 % |
| 16 | 84.7 % | 60.3 % | 63.3 % | 96.2 % |

## S8. Identifiability pilot

100 spectra, 50 bootstrap samples, 21 profile points (`paper/evidence/identifiability_pilot/summary.json`).

| criterion | local warns / criterion positive | local silent / positive | local warns / negative | local silent / negative |
| --- | ---: | ---: | ---: | ---: |
| profile flatness | 1 | 1 | 49 | 49 |
| bootstrap instability | 4 | 1 | 46 | 49 |

Profile flatness: sensitivity 50.0 % (1/2), specificity 50.0 % (49/98).
Bootstrap instability: sensitivity 80.0 % (4/5), specificity 51.6 %
(49/95). Few parameters are flagged by either criterion, so the sensitivities rest on
two and five cases. The local warning flags half of the parameters; it is a screen,
not a profile-likelihood test.

The 150-spectrum per-model campaign in the main text is a separate screening
campaign at 128 starts, 20 bootstrap samples and 11 profile points (final table 8, `paper/tables/final/table08_identifiability.md`);
the 100-spectrum pilot above uses 50 samples and 21 points. The two campaigns
are not pooled.

## S9. Internal baselines

| baseline | split | coverage | canonical | CPR |
| --- | --- | --- | --- | --- |
| B0 fixed model | development | 100 % | 10.0 % (132/1 315) | - |
| B6 pure AICc | development | 98.9 % | 49.2 % (647/1 315) | - |
| B7 no abstention | development | 100 % | 60.7 % (798/1 315) | 84.0 % |
| B8 production | development | 98.9 % | 60.7 % (794/1 309) | 84.5 % |
| B1 one start/no structural | development screen | 100 % | 45.5 % (5/11) | 65.0 % |
| B2 1 024 starts/no structural | development screen | 100 % | 63.6 % (7/11) | 75.0 % |
| B5 full pipeline | development screen | 100 % | 63.6 % (7/11) | 80.0 % |
| B1/B2/B5 | development, 140 spectra | 100/100/100 % | 45.0/48.3/48.3 % | 45.0/82.9/82.9 % |
| B1/B2/B5 | held-out full | 97.5/100/100 % | 6.2/22.5/30.0 % | 6.2/25.0/32.5 % |

B0, B6 and B7 are scored over the 1 315 label-eligible development spectra,
which are the 1 309 answered ones plus 6 labelled spectra on which production
abstains (`paper/evidence/reevaluation/outcomes.csv`); B8 is scored over the
1 309 answered. The development-screen rows use 20 spectra per split; the held-out rows use the
full 80-spectrum front. The exact numerators and denominators are in
`paper/evidence/internal_baselines/refit/summary.json`,
`refit_development_confirmation/summary.json` and `refit_holdout/summary.json`.

## S10. Robustness

| experiment | sample | result |
| --- | --- | --- |
| multistart 16→1 024 | 20 spectra | within 1 % of the best objective on 40, 40, 50, 70, 80, 75, 70 %; same top-1 as 1 024 starts on 13, 13, 13, 13, 13, 18, 20 of 20 |
| seed 42 + 1–10 | 100 `batterydev500` spectra | same top-1 on {{R-SEED-TOP1}}; same structural class on {{R-SEED-CLASS}}; seed 42 best on {{R-SEED42-BEST}}; quadrants {{R-QUADRANT-SS}}/{{R-QUADRANT-SU}}/{{R-QUADRANT-US}}/{{R-QUADRANT-UU}} stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median 1.6e-9, p95 1.6e-7, max 4.9e-4 on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 13/30; CPR 10/20 → 9/20 |

The multistart, weighting and Jacobian summaries are in
`paper/evidence/robustness/`; the seed quadrants are in
`paper/evidence/robustness/seeds/quadrants.json`. The best objective is the best
over all budgets, so the 1 024-start run does not always reach it. The top-1
changes with the weighting in 17 of 30 spectra: the ranking is sensitive to the
weighting, which is one more reason to report the model set.

Stability has three views: exact selected circuit {{R-SEED-TOP1}}, canonical topology
{{R-SEED-CANONICAL}} and structural class {{R-SEED-CLASS}} on the 100-spectrum
`batterydev500` panel. The structural class is order-invariant, so a canonically
equal pair is always in the same class and the three counts are nested
(`scripts/reproduce/class_agreement.py`, from the per-run rows in
`paper/evidence/robustness/seeds/results.jsonl`). In the DRT ablation the two arms
agree on the selected circuit for 259/304 spectra, on the canonical topology for
275/304 and on the structural class for 288/304. Ten transitions are alias-only and
51 are genuinely topology-unstable. The selected pools contain 18 alias reductions;
the separate candidate-pool audit counts 127 aliases. Seed 42 is the best objective on
{{R-SEED42-BEST}}, with median rank 6 and median relative regret 8.3e-7. Median topology
entropy is 0.474 and median modal margin is 0.682.

Two further samples separate the population estimate from the stress test.
The 300-spectrum, 11-seed, 15-bank design gives {{R-DESIGN-300-CANONICAL}} canonical Top-1
stability, {{R-DESIGN-300-TOP5}} raw Top-5 stability and median Jaccard {{R-DESIGN-300-JACCARD}};
the 150-spectrum replication gives {{R-REPLICATION-150-CANONICAL}}, {{R-REPLICATION-150-TOP5}}
and {{R-REPLICATION-150-JACCARD}}. The 100-spectrum × 20-seed battery campaign gives
{{R-STAB-20-TOP1}} production Top-1 stability, {{R-STAB-20-RAW-TOP5}} raw Top-5 stability,
{{R-STAB-20-PROD-TOP5}} production Top-5 stability, median raw Jaccard {{R-STAB-20-JACCARD-RAW}}
and median production Jaccard {{R-STAB-20-JACCARD-PROD}}. The three samples are not pooled:
the design sample is the population estimate, the 100 × 20 campaign is a two-source battery
stress test, and the `batterydev500` panel is deliberately enriched in hard cases.

The parsimony window is 8. On the development spectra, production differs from an
unprotected window-8 rule in {{R-PARSIMONY-CHANGES}} selections. The strict rule that never
promotes across a diffusion drop would lower agreement: on the 1 309 label-eligible answered
development spectra (canonical and class agreement need a published label), canonical
agreement is {{R-PARSIMONY-CANONICAL-ON}} with the strict rule and {{R-PARSIMONY-CANONICAL-OFF}}
without it, and class agreement {{R-PARSIMONY-CLASS-ON}} and {{R-PARSIMONY-CLASS-OFF}}; on all
2 928 answered spectra the diffusion-containing selection rate is {{R-PARSIMONY-DIFFUSION-ON}}
and {{R-PARSIMONY-DIFFUSION-OFF}}. The window is a declared policy trade, not an optimum.

## S11. Frequency holdout

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | 100.0 % (24/24) | 4.61e-3 |
| block | 79.2 % (19/24) | 1.24e-3 |
| high tail | 100 % (24/24) | 3.44e-2 |
| low tail | 100 % (24/24) | 2.28e-2 |
| random 1–5 | 75.0–95.8 % | 1.16e-3–2.40e-3 |

Each scheme attempted 24 spectra; the per-spectrum errors are in
`paper/evidence/frequency_holdout/per_spectrum.csv` and the summary is
`paper/evidence/frequency_holdout/summary.json`. Production answers 198 of the 216
runs, with median relative RMSE 2.36e-3; the raw AICc winner is evaluated on all 216,
with 3.41e-3. On the 198 runs that production answers, the two select the same circuit,
so the difference comes from the 18 runs on which production abstains. The
comparison is descriptive, not a leaderboard, and does not change the selector.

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
parameter recovery 5.92e-4. On the 147 harmonized spectra the top-1 agreement is {{R-HARMONIZED-147-TOP1}}, the
generating truth is recovered on {{R-HARMONIZED-147-ENGINE}} (EIS-Infer) vs {{R-HARMONIZED-147-AUTOEIS}} (AutoEIS), and
the median selected relative RMSE is 5.45e-3 vs 5.76e-3. The shared set holds
only seven simple topologies (blocking, one-arc and two-arc) drawn from the same families
that the EIS-Infer library contains, so this track tests ranking among given
candidates and not circuit discovery. The native workflow at 147 supported-family
spectra answered {{R-NATIVE-147-ENGINE}} (EIS-Infer) vs {{R-NATIVE-147-AUTOEIS}} (AutoEIS), with canonical truth
{{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}}; the 14-spectrum equal-CPU subset answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at
60 CPU-s per process. AutoEIS reached the CPU cap on all 14 spectra on the evaluation machine; because the cap is in CPU
seconds, this count depends on the speed of the machine.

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

The seed campaign shows {{R-SEED-TOP1}} exact stability, {{R-SEED-CANONICAL}} canonical
stability and {{R-SEED-CLASS}} structural-class stability (see S10). Ten transitions
disappear under canonicalisation and 51 remain genuine topology changes. The
candidate-pool audit counts 127 aliases across 100 spectra; the selected pools contain 18.
Aliases are reported, not hidden.

## S16. Diagnostic consensus

The four diagnostic selectors are modal topology, best observed objective,
median AICc by topology and frequency prediction. Their agreement with seed
42, median relative RMSE and complexity are in
the stability evidence under `paper/evidence/`. None is a production
policy. The independent stability-confirmation set does not exist; the
consensus thresholds remain provisional.

## S17. Frozen evaluation sets

The four sets are pairwise disjoint by construction; the manifests in
`paper/manifests/` record the exclusions. Every set was opened while the engine was
developed, and earlier configurations of the engine did not pass the GO gates on the
first set and on set A. All values below are from the final engine, so they are
re-evaluations of opened sets, not prospective tests; 22 confirmation spectra were
inspected while the final engine was tuned. The GO gates are in
`paper/evidence/confirmation-set-b/gates.json`.

| set | coverage | median held-out relative RMSE | Top-1 / Top-5 truth | structural insufficiencies | GO gates |
| --- | --- | --- | --- | --- | --- |
| First confirmation (150) | {{R-FIRST-COVERAGE}} | {{R-FIRST-RMSE}} | - / {{R-FIRST-TOP5}} | 4 | pass |
| Set A (150) | {{R-CORR1-COVERAGE}} | {{R-CORR1-RMSE}} | - / - | {{R-CORR1-TRAIN}} | pass |
| Set B (150) | {{R-CORR2-COVERAGE}} | {{R-CORR2-RMSE}} | {{R-CORR2-TOP1}} / {{R-CORR2-TOP5}} | {{R-CORR2-TRAIN}} | pass |
| Sealed final test (100) | {{R-FINAL-COVERAGE}} | {{R-FINAL-RMSE}} | - / {{R-FINAL-TOP5}} | {{R-FINAL-TRAIN}} | pass |

MRR of set B: {{R-CORR2-MRR}}. The Top-k endpoints are secondary because the
labelled denominators are 10 and 6 spectra.

### State distribution in the frozen sets

| state | first confirmation | set A | set B | final test |
| --- | ---: | ---: | ---: | ---: |
| `TopologyDependent` | 62 | 51 | 51 | 42 |
| `PredictionUnstable` | 49 | 52 | 55 | 34 |
| `ParametersNotIdentifiable` | 25 | 36 | 31 | 14 |
| `LibraryInsufficient` | 0 | 0 | 2 | 2 |
| `TrainSubsetInsufficient` | 4 | 5 | 5 | 4 |
| `PredictivelyEquivalent` | 10 | 5 | 6 | 4 |
| `DataInvalid` | 0 | 0 | 0 | 0 |
| `StableSelection` | 0 | 1 | 0 | 0 |
| `AmbiguousSelection` | 0 | 0 | 0 | 0 |
| `NoConsensus` | 0 | 0 | 0 | 0 |
| `OptimizationUnresolved` | 0 | 0 | 0 | 0 |

The table sums to the full sample in each column (150, 150, 150 and 100).
`StableSelection` is the last branch of the per-spectrum decision, and the
confirmation runs use one seed, so its rarity is a consequence of the decision
order and not evidence that no spectrum is stable (main text, Results:
confirmation and final test). The cross-seed consensus rule is separate and was
not evaluated on these sets.
Coverage is an answered-spectrum count; it is not a count of stable selections.
A spectrum is unanswered when its training subset is structurally insufficient
or its graduated decision is `Rejected`: in set B the six unanswered spectra are
the five `TrainSubsetInsufficient` and one rejected `LibraryInsufficient`, and in
the final test the four `TrainSubsetInsufficient`.
The state table is a descriptive re-read of the stored confirmation reports, and
the state counts are not a second confirmation.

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

