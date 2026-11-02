# Separating topological, predictive and parametric uncertainty in automated equivalent-circuit analysis of electrochemical impedance spectra

**José Iván González**

*Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*Corresponding author: jigonzalez930209@gmail.com*

*Manuscript — release candidate*

---

## Abstract

Equivalent-circuit analysis of electrochemical impedance spectra is intrinsically
non-unique: several topologies can fit the measured frequency band, and the
selected model can depend on candidate generation, initialization and the
optimization seed. We present EIS-Infer, a library-constrained framework that replaces an
unqualified top-1 answer with an auditable multimodel report. Each reported
model carries a certification status, a stability frequency and a
topology-conditioned parameter state, so a stable selection can be distinguished
from a coincidental one. Measurement quality is evaluated before predictive splitting, candidate fits are certified
and canonicalized, and the system returns a Top-5 model set together with
multiseed stability, held-frequency prediction disagreement and
topology-conditioned parameter diagnostics. In a critical multispectrum
campaign, only {{R-STAB-20-TOP1}} spectra retained the same top-ranked topology
across seeds, while the complete raw Top-5 set was stable in
{{R-STAB-20-RAW-TOP5}} ({{R-STAB-20-PROD-TOP5}} under the production parsimony
policy), showing that computational reproducibility does not imply selection
uniqueness. The corrected workflow answered {{R-CORR2-COVERAGE}} of an
independent confirmation set and {{R-FINAL-COVERAGE}} of a sealed final test,
with a reason code on every answered spectrum.
External controls confirmed equation and same-topology fitting consistency,
whereas candidate ranking remained method-dependent. Calibrated probabilistic
intervals, a universal abstention threshold and universal selector superiority
were not supported. The framework therefore reports competing hypotheses and
their predictive consequences rather than interpreting a single fitted circuit
as a unique physical mechanism.

**Keywords:** electrochemical impedance spectroscopy; equivalent-circuit
modeling; model selection; uncertainty; reproducibility; multimodel reporting.

---

## Introduction

### Non-uniqueness in equivalent-circuit interpretation

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in
frequency: charge transfer, double-layer charging, diffusion, coatings, porous
electrodes and instrumental artefacts. The measured spectrum is a complex
function of frequency, and the usual interpretation is an equivalent circuit
whose elements are fitted to the data [@barsoukov2005; @wang2021eis]. The circuit is not unique [@boukamp1986]. Different
topologies can describe the same band within the noise, and a better fit is not
evidence of a better mechanism.

The practical question is therefore not only "which circuit fits best" but
"what can this measurement support, and what can it not support". A single
topology hides the candidate space, the ranking rule, the initialization and the
predictive consequences of the alternatives behind one number.

### Why top-1 reporting is insufficient

Automated analysis has to solve a non-convex fitting problem with many local
minima, an initialization that changes the selected basin, a candidate library
that determines what can be found, a ranking rule with assumptions that are
rarely checked, a quality-control decision that can remove a valid measurement
and an uncertainty statement that is often absent. A top-1 output collapses all
of these choices into one circuit and gives the reader no way to distinguish a
stable selection from a lucky one.

Two uncertainty axes are routinely conflated. **Topological uncertainty** is the
question of which model class the data support. **Predictive uncertainty** is the
question of whether the competitive models make different predictions inside the
measured band. A third axis, **parametric uncertainty**, asks whether the
parameters of a given topology are identifiable. A report that does not
separate them cannot say whether a change of circuit matters.

### What existing tools do and what remains missing

Existing tools provide excellent fitters and, in some cases, automatic model
generation. `impedance.py` isolates the complex nonlinear least-squares (CNLS)
implementation [@murbach2020]. `pyimpspec` provides fitting, circuit utilities
and an independent implementation of the standard elements [@yrjana2022pyimpspec].
AutoEIS provides a native candidate-generation and ranking workflow
[@zhang2023autoeis; @sadeghi2025autoeis]. These tools are used here as
controls, not as a leaderboard.

What remains missing is an integrated decision contract: the candidate space,
the ranking rule, the abstention rule, the identifiability condition and the
reference comparison are not reported as separate, recomputable objects. The
gap is widest where two legitimate validation devices are confused. A
predictive split removes points on purpose; a quality-control rule that does not
know this can classify a valid measurement as invalid. This work makes that
separation explicit.

### Contributions

1. **Quality control before the split.** Measurement quality is assessed on the
   ingested spectrum, and the training-subset sufficiency is a separate report
   and a separate decision state.
2. **Certified canonical Top-5.** Candidates are fitted, certified and ranked;
   the report keeps a raw Top-5 independent of any policy.
3. **Multiseed stability.** Every change between seeds is classified, so
   instability is reported as a mechanism, not as noise.
4. **Train-only predictive disagreement.** Prediction is evaluated on held-out
   frequencies and reported as a raw AICc Top-5 envelope, never as a calibrated interval.
5. **Topology-conditioned identifiability.** Parameter reliability is reported
   per model, and mixed Top-5 sets emit `TopologyDependent`.

The paper does not claim a leaderboard against other software, a unique physical
mechanism or structural identifiability. The library is a declared prior; the
reference is fitted outside the ranking; the published dataset label is a label,
not an adjudicated truth.

Figure 1 shows the three data scopes of the pipeline: the measurement, the
train-only modelling subset and the test-only evaluation.

[[FIG01]]

## Methods

### Data partitions and governance

The evaluation uses several partitions, never pooled into one headline. Table 1
summarises their roles. Development banks are used to build and sanity-check the
method. The internal held-out front is never used to select candidates or
thresholds. External unlabeled banks have no circuit truth and are used for
coverage only. `frozen500` is synthetic and carries the generating circuit. The
confirmation and final-test sets were frozen, opened once and are never reused
as promotion sets (the first-confirmation spectra also serve the descriptive
identifiability campaign described in the Results).
Binomial proportions are reported with their counts; the registry stores a
Wilson 95 % score interval for every rate [@wilson1927].

**Table 1. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports (2 457 real + 512 synthetic) | method development | fitting, ranking, QC, stability |
| internal held-out | 80 | leave-family-out front | prediction and CPR |
| external unlabeled | 636 | no circuit truth | coverage and workflow |
| synthetic truth | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds | stress test (not a population estimate) |
| design / replication | 300 + 150 | 15 banks, 11 seeds | population stability |
| corrected set A | 150 | frozen, opened once | NO-GO governance |
| corrected set B | 150 | disjoint from set A, opened once | coverage and prediction |
| sealed final test | 100 | disjoint from A and B, opened once | final coverage and prediction |

The measurement-QC sequence is deliberate. The earlier pipeline assessed quality on the
training subset after the split, so deliberately removed frequencies looked like
acquisition gaps and valid measurements were rejected as `data_invalid`. The
current pipeline computes measurement quality before the split and keeps the two
layers separate. The first confirmation and its diagnostic replay are reported
as governance evidence, not as a promotion set.

The dataset records are cited in the reference list: BatteryDEV/AutoECM
[@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this
work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026],
NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa
et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation
[@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS
[@prussner2026siox], cobalt corrosion [@yang2026cobalt] and
Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is
[@eisgpt2026]; the stability stress-test records are
[@kuhn2025lg3500; @moertelmaier2025cells21700].

### Complex impedance and circuit representation

The measured impedance is a complex function of frequency:

$$
Z(\omega) = Z'(\omega) + j Z''(\omega), \qquad \omega = 2\pi f .
\tag{1}
$$

A circuit is a series/parallel expression over R, C, L, CPE and the classical
distributed elements W, Wo, Ws and G (Supporting Information, S18). Capacitive
arcs have `Z'' < 0`. Parameters follow the depth-first order of the circuit AST;
the canonical signature removes spelling and series-resistance aliases. The
library is a declared prior: the engine does not search all possible circuits.
Five generalised distributed elements — the anomalous finite Warburg elements
with a reflective or transmissive boundary (which include the blocking
transmission line with a CPE interface), the fractal and the finite-length
Gerischer elements and bounded spherical diffusion (S18) — are implemented with
analytic gradients but are **opt-in**: the default engine never proposes them,
and every result in this paper uses the classical set unless stated otherwise.

### Measurement QC and train sufficiency

Measurement QC is computed on the full ingested spectrum. It reports point
count, frequency span, density, duplicates, real acquisition gaps, robust
outliers, noise, phase and magnitude continuity, drift, saturation and sign
mix. The score is a descriptive penalty sum, not a probability. A spectrum below
the usability threshold is `DataInvalid` before any fit. Lin-KK [@boukamp1995; @schonleber2014] is evaluated on
the modelling subset and is reported separately from the full-spectrum
measurement QC; a Lin-KK failure is a modelling-consistency abstention, not a
missing-frequency artefact.

Train sufficiency is computed after the deterministic split, on the train
indices only. A subset is structurally insufficient when it has fewer than ten
points, spans less than one decade, is sparser than three points per decade or
keeps less than half of the ingested points. Overlapping train/test indices also
fail. A subset with fewer than four training points per fitted parameter is
reported as `marginal` with the reason code
`train_parameter_ratio_insufficient`, but the fit and the selection continue,
because parameter reliability is the job of the identifiability layer. The state
is `TrainSubsetInsufficient`, never `DataInvalid`, and every split report records
`qc_scope = full_measurement` and `modeling_scope = train_only`.

### Candidate generation and DRT

Candidates come from the DRT source, the heuristic families, the literature
shapes, the structural enumeration and an optional ML proposal/veto that never
removes physics evidence. The literature shapes always include the Randles
circuit with a semi-infinite Warburg element and with a Gerischer element, in
reserved budget slots. DRT is auxiliary candidate generation, not physical-mechanism
evidence. The distribution of relaxation times is written as

$$
Z(\omega) = R_\infty + \int_{-\infty}^{\infty}
\frac{\gamma(\ln\tau)}{1 + j\omega\tau}\,d\ln\tau .
\tag{2}
$$

TR-NNLS with an L-curve selector is the production solver [@saccoccio2014;
@wan2015; @ciucci2019]. TR-RBF is an audit/sensitivity solver; BHT, Loewner and
m(RQ)fit are audit implementations. GCV, modified GCV and LOO-CV were rejected
as production selectors on the current grid. Peaks are not interpreted as mechanisms without independent evidence.

After the library is fitted, a **neighbourhood search** fits the circuits one
edit away from the three best distinct models and from the best model carrying
a diffusion element: an element replaced by its in-band limit or by a physically
related element (`W`, `Wo`, `Ws` and `G` among themselves, `C` ↔ `CPE`), the
removal of an element, a branch or a whole arc, and the addition of a series
inductance or a Warburg tail. Every neighbour is warm-started from its parent's
optimum. A reduction is proposed only when, with the replaced element matched to
the parent inside the band, it reproduces the parent within twice the parent's
relative RMSE at every frequency. A neighbour must beat its parent by Akaike
evidence (ΔAICc ≥ 2), one that adds a diffusion element by more than the
parsimony window, and at the end of the search a neighbour is kept only if it
also beats the best library model by ΔAICc ≥ 2: the search changes the answer
only when it finds evidence beyond the library, never inside its tie.

### CNLS fitting and certification

Each candidate is fitted by Levenberg–Marquardt multistart with an analytic
Jacobian [@marquardt1963; @boukamp1986]. The normalized complex residual and the objective are

$$
r_i(\theta) = \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}
{|Z_i^{\mathrm{obs}}|},
\tag{3}
$$

$$
RSS(\theta) = \sum_{i=1}^{N}
\left[\Re(r_i)^2 + \Im(r_i)^2\right],
\tag{4}
$$

and the relative RMSE is

$$
RMSE_{\mathrm{rel}} = \sqrt{\frac{1}{N}\sum_{i=1}^{N}|r_i|^2}.
\tag{5}
$$

A fit is certified only when the objective and every residual are finite, every
parameter is finite and away from its bound, the optimizer converged and the
relative RMSE does not exceed the acceptance threshold (0.1). A stalled stop is
uncertified, not failed. Certification is separate from the termination flag: a
numerical stop is not scientific acceptability. The Top-5 membership flag is
lighter (converged and not discarded) and can admit fits above the RMSE
threshold; the absolute-fit gate (`LibraryInsufficient`) is what prevents such a
Top-5 from being presented as an answer. A comparison against a reference is
certified only when both the selection and the reference are certified, the
selected relative RMSE is inside the acceptance band and the selected AICc is at
least eight units better than the reference. The engine's own
`dominates_reference` flag does not use convergence; the certified dominance
reported here adds it. An abstention is `unknown`, not `failed`.

### Nesting-consistent fitting

A circuit B contains a circuit A when one edit — removing an element or a whole
arc and merging the series resistances left behind — turns B into A. At the
global optimum B then fits at least as well as A, and the weighted RSS (4) of
two fits of the same points is directly comparable, so

$$
B \supset A \;\Rightarrow\; RSS_B \le RSS_A
$$

is a testable invariant; a violation proves that the multistart missed B's
optimum. After the library pass every model is refitted, one nesting level at a
time, from the **embedding** of its best submodel — A's optimum on the shared
elements and the removed element at its null — and from three branches of it
(the removed element at three magnitudes of its range), by local refinement
only, without random starts; inverted models are repaired the same way until no
fit improves, and a new fit is kept only if its RSS is lower. Because the
data-derived parameter ranges depend on the circuit's structure, the embedding
widens B's ranges to contain A's optimum and searches the removed element's null
beyond its range; the library's own ranges and random starts are unchanged. Two
fits equal within 10⁻⁶ relative (plus 10⁻¹⁶ per point) count as equal, and
every surviving inversion is reported as a warning, so the invariant is
auditable.

### Reference certification and the certified positive relation

The reference circuit is fitted with the same protocol but outside the ranking,
so it audits the answer without changing it. A reference is certified when its
hypothesis row converged, carries a finite ΔAICc, a finite relative RMSE and a
positive parameter count. A selection is certified when its fit converged and
did not stall. A dominance is certified only when both sides are certified, the
selected relative RMSE is inside the acceptance band and the selected AICc is
at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra
whose reference is the selection, canonically equivalent to it, indistinguishable
from it, or certified-dominated by it, divided by the answered spectra with a
reference. The historical rule (identity + indistinguishability + dominance
without the certification filter) is reported only as a sensitivity analysis.
An abstention is never in the CPR numerator. Under the multimodel scope of this
paper the CPR is a secondary reference diagnostic, not the organising endpoint;
the primary evidence is the stability, prediction and identifiability report.

### Ranking and canonical Top-5

The ranking uses AICc with the effective number of observations [@akaike1974;
@hurvich1989; @burnham2002]:

$$
AIC = n_{\mathrm{eff}}\ln\left(\frac{RSS}{n_{\mathrm{eff}}}\right) + 2k,
\qquad n_{\mathrm{eff}} = 2N,
\tag{6}
$$

$$
AIC_c = AIC + \frac{2k(k+1)}{n_{\mathrm{eff}} - k - 1}.
\tag{7}
$$

The criterion difference is

$$
\Delta_i = AIC_{c,i} - \min_j AIC_{c,j}.
\tag{8}
$$

The production parsimony window promotes, within ΔAICc 8 of the best model,
the candidate with fewer parameters, but never across an evidenced diffusion
drop: a simpler model with fewer diffusion elements is promoted only when it
reproduces the complex fitted model within twice the complex model's relative
RMSE at every frequency, i.e. when the data cannot tell the two apart.

The raw Top-5 is the AICc order after certification and canonical
deduplication, before the parsimony/decision policy. The policy Top-5 moves the
selected model to the first position and keeps the remaining raw order; it never
rewrites the raw list. The production Top-5 applies the frozen window-8
parsimony policy and is reported separately. The confidence set is a descriptive
set of certified candidates within the ΔAICc window; it is not a coverage
statement and does not assign a probability of truth.

### Multiseed stability

The deterministic multiseed consensus fit (DMCF) uses a frozen panel of 11
seeds for scientific analysis and 20 for a critical audit, always at 1,024
starts per seed. Each seed keeps its own deterministic stream, and the panel is
aggregated by canonical topology. A primary model is reported only when the
modal frequency is at least 0.80, the Top-5 Jaccard is at least 0.80, the
modal model is certified in at least 90 % of its appearances and the
prediction spread, when evaluated, is at most 0.2; otherwise the output is a
model set. These thresholds are provisional: no independent stability
confirmation set exists (S16). Seed frequency is descriptive and is never interpreted
as a posterior probability. For two Top-5 sets $A$ and $B$, the Jaccard overlap is

$$
J(A,B) = \frac{|A \cap B|}{|A \cup B|}.
\tag{9}
$$

The selection entropy over the observed modal frequencies is

$$
H = -\sum_m p_m \ln p_m,
\tag{10}
$$

and the modal margin is the difference between the first and second modal
frequencies. Every transition between seeds is classified as stable, AICc-order
change or candidate-set change. The classifier is descriptive: it does not
promote a consensus selector.

### Held-frequency predictive disagreement

A deterministic split removes a fraction of the frequencies before fitting. The
pipeline fits only the train indices, selects on training evidence and evaluates
the selected model on the test indices. For the raw AICc Top-5 set $\mathcal{T}_5$, the
disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega)
- \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{11}
$$

where $d_m$ is the model response. The envelope is a descriptive spread, not a
calibrated predictive interval. Split-conformal, combined and parametric
intervals were tested and are retained as negative evidence.

### Topology-conditioned identifiability

Every parameter of every model in the per-model Top-5 campaign receives one state:
`within_model_stable`, `topology_dependent`, `bound_limited` or
`not_identifiable`. The assessment combines the weighted Jacobian rank, the
relative covariance and profile likelihood/bootstrap diagnostics [@raue2009;
@efron1979]. For parameter
$j$,

$$
PL_j(\theta_j) = \min_{\theta_{-j}} RSS(\theta_j, \theta_{-j}).
\tag{12}
$$

Topology dependence compares parameters of the same positional name (for
example the first resistance of an arc, in depth-first order) across the Top-5
models: a profile interval that does not overlap between two models marks the
parameter `topology_dependent`. The name is a positional label and not a
physical identity, so the state is a screening flag and not a mechanistic
claim. Parameters are never averaged across non-homologous models. A mixed Top-5 that
contains both locally identifiable and non-identifiable models emits
`TopologyDependent`.

### External comparison tracks

Five tracks separate different questions:

- **A — equation equivalence.** The same element equations are evaluated against
  an independent implementation over a frequency grid.
- **B — same-topology fitting.** The same circuit and data are fitted by each
  tool; this isolates the CNLS implementation.
- **C — harmonized ranking.** All tools receive the same candidate set and
  starting point.
- **D — native workflow.** Each tool uses its own candidate generation and
  ranking, with declared budgets.
- **E — budget curve.** The external tool budget is varied to show what the
  workflow needs before it converges.

Unsupported families are separated from failed runs. No track is a leaderboard.

### Confirmation and final-test protocol

The corrected pipeline was frozen before the first corrected confirmation. Set
A (150 spectra) was opened once; its first run exposed an over-strict
points-per-parameter clause and was NO-GO. A second, disjoint 150-spectrum set
B, excluding every spectrum opened in set A and the sealed test, was then
frozen and opened once; with the ratio clause demoted to a warning it passed the
pre-registered gates. Set A is never reused as a promotion set. The sealed
100-spectrum final test was opened once after the set-B GO and evaluated with
the same endpoints; it is disjoint from set A, set B, the first confirmation and
its replay. The first confirmation and its diagnostic replay are reported as
governance evidence and are never reused as promotion sets. Table 2 lists the
frozen configuration.

**Table 2. Frozen configuration.**

| item | value |
| --- | --- |
| optimizer | Levenberg–Marquardt multistart |
| initialisation | log-uniform over parameter boxes |
| scientific starts | 1 024 |
| screening starts | 32 |
| root seed | 42, with pure per-start derivation |
| split | random log-frequency, 20 %, seed 7 |
| measurement QC scope | full ingested spectrum |
| modelling scope | training indices only |
| ranking | AICc; raw Top-5 and production policy reported separately |
| parsimony window | ΔAICc 8 (production policy; raw AICc reported separately) |
| Top-5 | canonical unique certified models; raw and production views |
| confidence set | ΔAICc 8, descriptive, `calibrated = false` |
| probabilistic intervals | disabled |
| universal abstention | disabled |
| DRT | auxiliary candidate generation |
| identifiability | topology-conditioned |
| decision states | 11 |

## Results

### Computational and mathematical validation

Table 3 lists the headline outcomes; the subsections below give the evidence
for each row.

The element equations agree with the independent `pyimpspec` implementation.
Across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz), the
maximum relative complex error is at most {{R-EQ-MAX}} for all eight
elements and the tolerance is $10^{-6}$ (Table 4). The same-topology fitting
control is also consistent: `pyimpspec` answers {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a
median relative RMSE of {{R-PYIMPSPEC-RMSE}}, a median relative RSS of
{{R-PYIMPSPEC-RSS}} and a median parameter recovery of {{R-PYIMPSPEC-PARAM}}.
`impedance.py` answers 48/48 spectra with a median relative RSS of
{{R-IMP-RSS-OURS}}, the same value as the EIS-Infer engine. AutoEIS answers
21/21 same-topology spectra with a median relative RMSE of {{R-AUTOEIS-SAME-RMSE}}
against {{R-AUTOEIS-SAME-ORACLE}} for the EIS-Infer oracle (the generating circuit fitted by the engine). These controls support the fitting
implementation; they do not support a ranking claim.

**Table 3. Main outcomes.**

| outcome | value |
| --- | --- |
| Top-1 selected stable in all 20 seeds | {{R-STAB-20-TOP1}} |
| Raw Top-5 stable in all 20 seeds | {{R-STAB-20-RAW-TOP5}} |
| Production Top-5 stable in all 20 seeds | {{R-STAB-20-PROD-TOP5}} |
| Median raw Top-5 Jaccard | {{R-STAB-20-JACCARD-RAW}} |
| Median production Top-5 Jaccard | {{R-STAB-20-JACCARD-PROD}} |
| Median seed entropy (nats) | {{R-STAB-20-ENTROPY}} |
| Seed pairs stable | {{R-CAUSE-STABLE}} |
| Seed pairs with an AICc-order change | {{R-CAUSE-AICC}} |
| Seed pairs with a candidate-set change | {{R-CAUSE-CANDIDATE}} |
| Corrected set B coverage | {{R-CORR2-COVERAGE}} |
| Corrected set B median RMSE | {{R-CORR2-RMSE}} |
| Sealed final-test coverage | {{R-FINAL-COVERAGE}} |
| Sealed final-test median RMSE | {{R-FINAL-RMSE}} |
| Identifiability states (stable / topology / bound / non-identifiable) | {{R-IDENT-STABLE}} / {{R-IDENT-TOPOLOGY}} / {{R-IDENT-BOUND}} / {{R-IDENT-NONID}} |
| DRT Top-5 truth, with / without | {{R-DRT-TOP5-DEFAULT}} / {{R-DRT-TOP5-NODRT}} |
| DRT Top-1 truth, with / without | {{R-DRT-TOP1-DEFAULT}} / {{R-DRT-TOP1-NODRT}} |

### Topological stability across seeds

The critical campaign fits 100 spectra from two battery sources
(`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) with 20 seeds at
1,024 starts. This is a two-source battery stress test, not a population estimate.
The production Top-1 is stable on {{R-STAB-20-TOP1}} spectra. The raw AICc Top-5 is
stable on {{R-STAB-20-RAW-TOP5}}, and the production Top-5 (the same ranking with the frozen
window-8 parsimony policy) is stable on {{R-STAB-20-PROD-TOP5}}. The median raw Top-5 Jaccard
is 0.846 (production 0.907), the median seed entropy is 0.325 nats, and the
median modal frequency is 0.90. The separate 300-spectrum, 11-seed,
15-bank design gives 53.0 % canonical Top-1 stability and 13.3 % raw Top-5
stability, with median Jaccard 0.667; the 11-seed `batterydev500` hard-case
panel gives 25/100 exact, 32/100 canonical and 34/100 class stability, with
quadrants 22/3/64/11. The three samples are reported separately and are not
pooled.

The full-budget causal audit classifies all 19,000 seed pairs: {{R-CAUSE-STABLE}} are stable,
{{R-CAUSE-AICC}} are AICc-order changes and {{R-CAUSE-CANDIDATE}} are candidate-set changes; the
remaining taxonomy categories have zero assigned pairs in this run. The
instability is therefore multimodel competition and criterion reordering, not an
unexplained numerical artifact. Reducing the budget does not remove it: 512
starts reproduces the 1,024-start top-1 on 86.0 % of the 1,000 spectrum-seed
pairs, below the 95 % gate, and the best post-hoc adaptive policy reaches
88.5 % at 0.86x cost. The 1,024-start budget stays.

Figure 2 summarises the multiseed stability of the 100 × 20 campaign and
Figure 3 the topology and parameter quadrants of the 11-seed panel.

[[FIG02]]

[[FIG03]]

### Top-5 membership and predictive disagreement

The native envelope campaign evaluates 1,800 train-only splits (300 design
spectra x 6 schemes) at 1,024 starts. The raw AICc Top-5 envelope is present on
98.7 % of interleaved runs, 93.3 % of random-log-frequency runs, 90.7 % of block
runs, 90.3 % of leave-one-decade runs, 98.7 % of high-frequency tail runs and
98.3 % of low-frequency tail runs. Median test relative RMSE is 6.61e-3 for
interleaved, 3.39e-3 for block, 4.15e-3 for random-log-frequency, 5.30e-3 for
leave-one-decade, 3.22e-2 for high-tail and 1.75e-2 for low-tail. The two
extrapolation tails are the hardest and are reported separately.

Figure 4 shows the relation between maximum raw Top-5 spread and held-out error
across the 1,800 splits. Disagreement is informative but not a calibrated error
bar: some low-spread cases still have large held-out error, and some high-spread
cases are predictively equivalent on the measured band. The model set is the
honest output when the alternatives disagree; a forced top-1 would hide the
disagreement.

[[FIG04]]

### Parameter interpretation depends on topology

The per-model campaign covers the 150 spectra of the first confirmation set
(the NO-GO set, used here only for a descriptive campaign and not as a promotion
endpoint) x 5 models = 750 fitted models and
5,956 parameters at 128 starts, 20 bootstrap samples and 11 profile points.
Each parameter is classified independently: 2,267 are
within-model stable, 2,599 are topology-dependent, 295 are bound-limited and 795
are not identifiable. Bootstrap success is 10,602/15,000 (70.7 %); profile
likelihood is finite for 5,782/5,956 parameters (97.1 %). A parameter that is stable
inside one topology can change sign or interval when a competing topology is
used, so reporting a single parameter vector without the model is not a
topology-free statement.

Figure 5 shows the parameter states and the per-rank uncertainty success.

[[FIG05]]

### External ranking and workflow comparison

The external tracks separate fitting from ranking. Equation equivalence and
same-topology fitting agree with independent implementations to numerical
precision [@murbach2020; @yrjana2022pyimpspec]. The harmonized candidate set gives a top-1 agreement of {{R-HARMONIZED-147-TOP1}}; the
EIS-Infer recovers the generating truth on {{R-HARMONIZED-147-ENGINE}} and AutoEIS on
{{R-HARMONIZED-147-AUTOEIS}}. On the native workflow, EIS-Infer answers
{{R-NATIVE-147-ENGINE}} and AutoEIS {{R-NATIVE-147-AUTOEIS}}; canonical truth is
{{R-NATIVE-147-ENGINE-TRUTH}} and {{R-NATIVE-147-AUTOEIS-TRUTH}}. On the 14-spectrum
equal-CPU subset at 60 CPU-seconds per process, EIS-Infer answers
{{R-EQUALCPU-14-ENGINE}} and cold-start AutoEIS {{R-EQUALCPU-14-AUTOEIS}}. These are controls with declared budgets; they are not a
leaderboard and they do not establish universal superiority. The harmonized
set holds only seven simple topologies (blocking, one-arc and two-arc) and
tests ranking among given candidates, whereas the native workflow also tests
candidate generation, which is why the two tracks give different truth rates
for EIS-Infer ({{R-HARMONIZED-147-ENGINE}} and {{R-NATIVE-147-ENGINE-TRUTH}}).

**Table 4. External comparison by track.**

| track | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | {{R-EQ-SUCCESS}} | max relative complex error {{R-EQ-MAX}} |
| same-topology fitting | pyimpspec 5.2.0 | {{R-PYIMPSPEC-COVERAGE}} | median relative RMSE {{R-PYIMPSPEC-RMSE}}; RSS {{R-PYIMPSPEC-RSS}} |
| same-topology fitting | impedance.py 1.7.1 | 48/48 | median relative RSS {{R-IMP-RSS-OURS}} |
| same-topology fitting | AutoEIS 0.0.44 | 21/21 | median relative RMSE {{R-AUTOEIS-SAME-RMSE}} vs {{R-AUTOEIS-SAME-ORACLE}} |
| harmonized ranking | AutoEIS 0.0.44 | 147 | top-1 {{R-HARMONIZED-147-TOP1}}; truth {{R-HARMONIZED-147-ENGINE}} vs {{R-HARMONIZED-147-AUTOEIS}} |
| native workflow | AutoEIS 0.0.44 | 147 | answered {{R-NATIVE-147-ENGINE}} vs {{R-NATIVE-147-AUTOEIS}}; canonical truth {{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}} |
| equal-CPU subset | AutoEIS 0.0.44 | 14 | answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at 60 CPU-s |

Figure 6 summarises the external comparison by track.

[[FIG06]]

### DRT improves candidate coverage but is not mechanistic proof

The 304-spectrum ablation, run on synthetic `frozen500` spectra at 128 starts,
compares the default candidate source with the same pipeline without DRT. Top-5 recall is {{R-DRT-TOP5-DEFAULT}} with DRT and {{R-DRT-TOP5-NODRT}} without it;
Top-1 truth is {{R-DRT-TOP1-DEFAULT}} and {{R-DRT-TOP1-NODRT}}. Median run time is 235 ms and 222 ms, a
5.9 % increase. DRT is therefore useful for candidate generation, but the peaks
are not interpreted as a physical mechanism and no alternative DRT solver is
promoted.

Figure 7 shows the candidate-source ablation.

[[FIG07]]

### Certified-reference analysis

The certified positive relation is a secondary reference diagnostic,
not the organising result. On development material it is {{R-DEV-CPR}}; on the
held-out front it is {{R-HELD-CPR}} with {{R-HELD-INCONCLUSIVE}} inconclusive
comparisons because the reference fit is not certified, while the historical
rule would report {{R-HELD-HISTORICAL}}. The difference is not a contradiction:
the historical rule counts identity, indistinguishability and dominance without
a certification filter, while the certified rate counts identity,
indistinguishability and certified dominance. Only the dominance clause requires
both fits to be certified. The held-out result therefore says that most
reference fits cannot support a dominance claim, not that the framework fails to
fit.

The `batterydev-all` labels are partly degenerate: 68 % of the three-arc
`RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra
carry a second block below 10 % of the largest resistance. The strict
exact/canonical rates are therefore conservative lower bounds on topological
agreement, not a complete failure of the fit.

### Confirmation and final test

Corrected set B answered {{R-CORR2-COVERAGE}} with a median train-only
relative RMSE of {{R-CORR2-RMSE}}, {{R-CORR2-TOP5}} Top-5 truth, {{R-CORR2-TOP1}}
Top-1 truth and {{R-CORR2-MRR}} MRR; {{R-CORR2-TRAIN}} spectra were structurally
insufficient. The sealed final test answered {{R-FINAL-COVERAGE}} with
{{R-FINAL-RMSE}}, {{R-FINAL-TOP5}} Top-5 truth and {{R-FINAL-TRAIN}} structural
insufficiencies. `data_invalid` is zero in both sets. Coverage counts answered
spectra, not stable selections; a spectrum is unanswered when the training
subset is structurally insufficient or the graduated decision is `Rejected`.
The six unanswered spectra of set B are the five `TrainSubsetInsufficient`
and one `LibraryInsufficient` spectrum that was rejected; the other five
`LibraryInsufficient` spectra were answered (a non-rejected decision) and carry
the `LibraryInsufficient` model-set state. In the final test the four unanswered spectra are the four
`TrainSubsetInsufficient`. In set B the dominant states were
`TopologyDependent` (49/150), `PredictionUnstable` (45/150) and
`ParametersNotIdentifiable` (44/150), with six `LibraryInsufficient`, five
`TrainSubsetInsufficient` and one `PredictivelyEquivalent`; `StableSelection`
was not emitted in any closed set. The first confirmation, its diagnostic replay
and corrected set A remain visible as governance evidence in the inset
of Figure 8; they are not pooled with the promotion sets.

[[FIG08]]

### Negative decisions

Table 5 records the negative decisions. Calibrated probabilistic intervals were
not adopted because no level stayed within the plus/minus 5-point band on both
split schemes. A universal abstention threshold was not adopted because
cross-bank transfer failed. A calibrated topology probability was not adopted
because the 192-spectrum audit gave an expected calibration error of 0.055-0.078,
above the 0.05 gate. Adaptive start budgets, alternative optimizers, alternative
DRT solvers and a predictive tie-break were tested and not promoted. Universal
superiority over external tools is not supported by the evidence. The
calibration, abstention, risk-coverage, DRT-selector and adaptive-budget
summaries are in `paper/evidence/negative/`.

**Table 5. Negative decisions.**

| proposal | evidence | decision |
| --- | --- | --- |
| calibrated probabilistic intervals | `paper/evidence/negative/calibration/`; plus/minus 5-point band | not adopted |
| universal abstention | `paper/evidence/negative/abstention/`; cross-bank transfer | not adopted |
| calibrated topology probability | `paper/evidence/negative/topology_calibration/`; ECE 0.055-0.078 > 0.05 | not adopted |
| adaptive start budget | `paper/evidence/negative/adaptive_budget/`; 88.5 % at 0.86x cost | rejected |
| alternative optimizers | `paper/evidence/optimizer_pilot/`; six-strategy pilot | not promoted |
| alternative DRT solvers | `paper/evidence/negative/drt_*/`; 100-spectrum audit | not promoted |
| predictive tie-break | `paper/evidence/negative/policy/`; policy grid | not promoted |
| universal superiority | external tracks | forbidden claim |

## Discussion

### Reproducibility is not selection uniqueness

The same binary and seed reproduce a decision trace, but the selected topology
changes across seeds. Exact reproducibility is therefore not inferential
robustness. The dominant uncertainty is multimodel competition: a different
initialization lands in a different basin, the AICc order changes among
near-equivalent candidates, or the candidate set itself changes. More starts
reduce but do not remove this competition: the production Top-1 is stable on
{{R-STAB-20-TOP1}} spectra and the raw Top-5 on {{R-STAB-20-RAW-TOP5}} in the 100 × 20 battery stress test.
A report that shows only the production seed hides the instability that the
campaign makes measurable.

### Topological and predictive uncertainty are different axes

Changing the topology does not always change the response inside the measured
band. The quadrant analysis on the 11-seed `batterydev500` panel separates
stable-topology/stable-parameter, stable/unstable, unstable/stable and
unstable/unstable cases. The largest group is unstable topology with stable
conditional parameters (64/100), which means that the data often support several
circuits whose parameters are locally well-determined. The predictive envelope
adds the complementary question: when the raw Top-5 members disagree on
held-out frequencies, the disagreement is reported; when they agree, the model
set is predictively equivalent on that band. Neither axis is a probability
statement.

### Parameter interpretation must be model-conditioned

Parameter identifiability is conditional on the topology. A parameter can be
stable inside a model and topology-dependent across the Top-5. The engine
therefore reports per-model states and never averages parameters across
non-homologous circuits. The local covariance warning is a screen, not a
structural-identifiability test: it is sensitive to bootstrap instability but
over-flags relative to profile likelihood.

### What external controls establish and what they do not

The equation and same-topology controls establish that the fitting implementation
is consistent with independent tools. They do not establish that the ranking is
better. The harmonized and native tracks show that candidate generation and
ranking remain method-dependent, and the equal-CPU subset shows that cold-start
workflows have a different cost profile. The correct conclusion is narrower than
a leaderboard: fitting can agree while selection differs.

### Limitations

The framework does not search all possible circuits and does not identify a
unique physical mechanism. The labelled denominators are small (10 and 6 spectra
for the corrected Top-k endpoints), so Top-1/3/5 are secondary. The first confirmation and corrected set A are reported as failures and are not
reused. No expert panel, dummy cells or multi-institutional validation was
performed. No independent third-party reproduction was performed. Calibrated
probabilistic intervals, a universal abstention threshold and a calibrated
topology probability were not supported. AutoEIS cannot express W/Wo/Ws/Gerischer
families; those families are unsupported, not failed. The full-sample equal-CPU
extension was not run.

### Practical recommendation for EIS reporting

An automated EIS report should include, at minimum: the selected circuit; the
Top-5 model set; multiseed stability; prediction disagreement on held-out
frequencies; a topology-conditioned identifiability state for each parameter; a
reason code; and the library and configuration. The report should state which
part of the evidence is a label, which part is a response comparison and which
part is a certified reference comparison. A single circuit without these objects
is not an auditable result.

## Conclusion

Automated equivalent-circuit analysis should not report a single topology as if
it were a unique physical mechanism. The evidence in this work shows that
topological stability, predictive disagreement and parameter identifiability are
separate axes, and that a multimodel report is the defensible output when the
data support several circuits. The corrected pipeline reaches high coverage on a
frozen confirmation and a sealed final test while keeping the failed runs and
the negative decisions visible. The contribution is the contract, not a
leaderboard: a declared library, certified fits, a canonical Top-5, a
train-only predictive envelope and topology-conditioned parameter diagnostics.

The limits are equally part of the result. A universal selector, calibrated
probabilistic intervals, a universal abstention rule and a calibrated topology
probability were not supported. Future work should test the report on an
independent multi-institutional corpus and with an expert panel; until then, the
framework should be read as an auditable uncertainty report, not as a replacement
for physical interpretation.

## Data and code availability

The engine, schemas, paper scripts, exact evaluated spectra, labels, source
manifests, final tables, figures, registry and reproduction capsule are in the
repository:

`https://github.com/jigonzalez930209/eis-infer`

The repository is private during review and becomes public with the library
release; reviewers can request access. The per-spectrum campaign
reports are not committed; they are large and are regenerated from the exact
inputs in `datasets/` with the frozen engine. The smoke capsule runs the engine
on three small spectra and verifies the twelve report artefacts plus
`report.json`. The dataset sources and licences are listed in `datasets/README.md`
and cited in the reference list. The full source catalogue (45 adapters, 48
banks, 142 691 spectra) is described in `docs/DATA.md`; not every catalogued
source enters every campaign. The complete corpus is published as a single
normalized Zenodo dataset (10.5281/zenodo.23835930): 142 691 engine-ready
spectra in 48 banks and seven sectors, with the source reference, adapter and
transformation recorded for every bank. The record contains one checksum file,
the format guide, the provenance table and the licence notes; the raw source
archives are not redistributed. The manuscript's exact evaluated subset remains
the `datasets/` tree.

## Supporting information

The Supporting Information contains the detailed confirmation history, per-bank
tables, the full identifiability counts, the DRT methods and selectors, the
external-tool logs, the optimizer grid, the equations with their code anchors,
and the twelve long-form tables. The main text keeps five tables and eight
figures; the supplement keeps the audit detail.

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

