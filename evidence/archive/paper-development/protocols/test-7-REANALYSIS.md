# Test 7 — post-hoc re-analysis (all networks and N0 controls)

**Status:** exploratory. The frozen protocol (`PROTOCOL.md`), its primary verdict
(**FAIL**: Q1 8/15, Q2 13/15, Q3 0/33, Q4 0/33) and the frozen evidence
(`paper/evidence/test-7/results.json`) are unchanged. This note documents a
re-analysis performed after the opening. It cannot restore prospective status;
it exists to put statistical weights on the gate choice and to use the networks
that the original gate excluded.

## 1. Population

The run tree is the one written by `scripts/test7/lab.py open` (33 spectra × 11
seeds). The re-analysis uses **all eleven built networks**, not only N1–N5:

| set | networks | spectra |
| --- | --- | ---: |
| all | N1, N1_1, N1_2, N2, N3, N4, N5, N6, N7, N8, N9 | 33 |
| gated (frozen) | N1–N5 | 15 |
| main | N1–N9 | 27 |
| secondary | N1_1, N1_2, N6–N9 | 18 |

The N0 controls in the bank are 3 open sweeps and 15 precision-resistor sweeps
(11.4 Ω, 100.6 Ω, 1 kΩ, 9.97 kΩ, 99.7 kΩ, three sweeps each). The bank contains
**no** `short`, `comp` (component alone) or `repeat` rows; those controls from
`LAB_PLAN.md` cannot be analysed until the raw exports are imported.

## 2. Statistical model

The protocol itself says that replicates of one network are distinct
measurements but **not independent samples** (`PROTOCOL.md` §3). The primary
unit is therefore the network, not the spectrum.

For each endpoint, with `k_i` successes out of `n_i = 3` replicates:

```
k_i ~ Binomial(n_i, p_i)
p_i ~ Beta(mu * kappa, (1 - mu) * kappa)
mu ~ Uniform(0, 1)
kappa ~ HalfNormal(10)        (sensitivity: log-uniform, Gamma(2, 0.1))
```

`mu` is the expected rate for a new network from the same (assumed
exchangeable) population; `kappa` is the between-network concentration. The
posterior is computed on a grid (301 × 161). Reported intervals are 95 %
credible intervals. The cluster bootstrap resamples networks (20 000 draws) and
gives a non-parametric check. The posterior-predictive pass probability simulates
a new 15-spectrum test (5 networks × 3 replicates) from the posterior.

The N0 controls are **not** Bernoulli trials: they have no circuit truth. They
characterise the measurement chain and enter as a descriptive covariate, not as
extra successes or failures. Their errors include the resistor tolerance (not
recorded), so they are an upper bound on the instrument error, not a clean
calibration.

## 3. Results

### All networks (primary seed 42)

| endpoint | all 11 | gated 5 | main 9 | secondary 6 |
| --- | ---: | ---: | ---: | ---: |
| top-1 class | 16/33 = 48.5 % | 8/15 = 53.3 % | 16/27 = 59.3 % | 8/18 = 44.4 % |
| top-5 class | 26/33 = 78.8 % | 13/15 = 86.7 % | 22/27 = 81.5 % | 13/18 = 72.2 % |
| top-1 canonical | 5/33 = 15.2 % | 2/15 = 13.3 % | 5/27 = 18.5 % | 3/18 = 16.7 % |
| top-1 stable, 11 seeds | 28/33 = 84.8 % | 13/15 = 86.7 % | 23/27 = 85.2 % | 15/18 = 83.3 % |

Network-majority results (at least 2 of 3 replicates): top-1 class 5/11,
top-5 class 9/11, canonical 0/11. The exact built topology is never the
majority selection of any network; the 48.5 % headline is a **class** match that
accepts a series lead inductance and a lossy capacitor (CPE read as C).

### Hierarchical model (all 11 networks)

| endpoint | mean mu | 95 % CI | P(pass 15 at 50 %) | at 75 % | at 83 % | at 90 % |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| top-1 class | 49.3 % | 26.5–72.1 % | 48.5 % | 12.3 % | 5.6 % | 3.3 % |
| top-5 class | 75.7 % | 57.0–89.7 % | 93.2 % | 52.0 % | 34.9 % | 19.3 % |
| top-1 canonical | 19.7 % | 7.5–36.2 % | 3.0 % | 0.1 % | 0.0 % | 0.0 % |
| top-1 stable, 11 seeds | 80.3 % | 63.4–92.2 % | — | 64.3 % | 46.8 % | 27.0 % |

Stability is not correctness: a stable wrong answer counts as stable, and an
unstable spectrum can still contain the correct circuit among the seeds.

The cluster-bootstrap 95 % intervals confirm the width: top-1 class 24.2–72.7 %,
top-5 class 63.6–93.9 %, canonical 6.1–24.2 %. The gated-five bootstrap interval
for top-1 is 20.0–86.7 %: five networks cannot resolve a 75 % gate.

### Gate implications

* The **75 % top-1 gate** is not supported: the posterior mean is ~49 %, and the
  probability that a new 15-spectrum test reaches 75 % is ~12 %.
* The **90 % top-5 gate** is not supported: mean ~76 %, P(pass) ~19 %.
* The post-hoc **50 %/83 %** pair is not a conservative relaxation; it sits at
  the observed performance (P(pass) 48.5 % and 34.9 % respectively). It is a
  description, not a prospective test.
* A coherent alternative is a **single non-inferiority margin** relative to the
  development performance (top-1 79.5 %, top-5 93.0 %). A 10-point margin gives
  gates 69.5 %/83.0 %; the posterior-predictive pass probabilities are ~18 % and
  ~35 %. The data do not support a 10-point non-inferiority claim for top-1.
* Q3 0/33 (95 % CI 0–10.4 %) and Q4 0/33 are safety results. The engine reached a
  selection state on only 1 of 33 spectra, so Q3 is evidence of caution, not of
  accuracy; it can be passed by abstaining.

### N0 controls

| precision R | max abs(Z) error | max phase | at 16–1 634 Hz |
| ---: | ---: | ---: | --- |
| 11.4 Ω | 11.96 % | 3.91° | ~10.5 % |
| 100.6 Ω | 2.90 % | 0.46° | ~2.2 % |
| 1 kΩ | 0.76 % | 0.12° | ~0.7 % |
| 9.97 kΩ | 1.11 % | 1.72° | ~0.9 % |
| 99.7 kΩ | 5.80 % | 11.73° | ~0.8 % (phase <0.1° up to 1.6 kHz) |

Open circuit: C = 2.30 × 10⁻¹⁰–5.55 × 10⁻¹⁰ F. At the characteristic
frequencies of the networks (16 Hz–4.8 kHz), the 1 kΩ and 10 kΩ resistors are
within ~1 % in |Z| and ~0.1° in phase; the 100 Ω resistor is within ~2–3 %.
The 10 ms RC networks (N1_1, N1_2, N5) fail 0/3 despite this small error, and
N3/N6 (1 kΩ arc) fail 2/3 and 3/3. The extra arcs are therefore not explained
by the measured instrument error at those frequencies; they are a
model-selection effect. N8/N9 use 28.9 Ω, between the 11.4 Ω and 100.6 Ω
controls, and still match 2/3 and 3/3, so error magnitude alone does not
predict failure.

The topological pattern is stronger: the two-arc networks N4, N7 and N9 are
9/9 in top-1 class; the one-arc networks are 7/24. The engine tends to add a
series inductance, a CPE or an extra arc to a single arc, and the class match
does not survive.

## 4. Decision

The defensible statements are:

1. **Frozen verdict: FAIL.** Do not replace it with a post-hoc pass.
2. **All-network estimate:** top-1 class 48.5 % (95 % CI 24–73 % by cluster
   bootstrap), top-5 class 78.8 % (64–94 %), canonical 15.2 % (6–24 %).
3. **The top-5 result is the robust one.** It supports a screening claim
   (truth in the five best), not a 90 % shortlist guarantee and not a 75 %
   top-1 claim.
4. **Relaxing the gates is not a statistical fix.** The 50/83 pair matches the
   observed performance; choosing it after the opening makes it exploratory.
   A new prospective claim needs a pre-registered single margin and a sample
   powered at the network level (not 5 networks).
5. **The N0 controls should be reported, but not over-interpreted.** They show
   the instrument error is small at the relevant frequencies for the 1 kΩ and
   10 kΩ arcs, so the paper's "leads and instrument" explanation is incomplete.
   They also include resistor tolerance and lack the short/component/repeat
   controls, so they are not a clean error model.

## 5. Reproduction

```bash
python3 scripts/test7/restats.py --run /path/to/test7-open \
  --out paper/evidence/test-7-reanalysis \
  --figures paper/figures/test7-reanalysis
```

The run tree is the one written by `scripts/test7/lab.py open` (33 spectra × 11
seeds). The frozen evidence in `paper/evidence/test-7/` is not modified. The
generated report is `paper/evidence/test-7-reanalysis/REPORT.md`; the JSON is
`summary.json`; the figures are in `paper/figures/test7-reanalysis/`.
