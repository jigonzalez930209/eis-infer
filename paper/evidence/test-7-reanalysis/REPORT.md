# Test 7 — post-hoc re-analysis with all networks and the N0 controls

**Status: exploratory.** The frozen test-7 verdict is FAIL (Q1 8/15, Q2 13/15,
Q3 0/33, Q4 0/33). This report re-analyses the same run tree after the opening;
it cannot restore prospective status. It exists to put statistical weights on the
gate choices and to show what the secondary networks add.

## 1. All networks, not only the gated five

| network | built | spectra | top-1 class | top-5 class | canonical | selection states |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| N1 | `R0-C1` | 3 | 1/3 | 2/3 | 1/3 | 0/3 |
| N1_1 | `p(R1,C1)` | 3 | 0/3 | 3/3 | 0/3 | 0/3 |
| N1_2 | `R0-C1` | 3 | 0/3 | 1/3 | 0/3 | 0/3 |
| N2 | `p(R1,C1)` | 3 | 3/3 | 3/3 | 0/3 | 1/3 |
| N3 | `R0-p(R1,C1)` | 3 | 1/3 | 2/3 | 0/3 | 0/3 |
| N4 | `R0-p(R1,C1)-p(R2,C2)` | 3 | 3/3 | 3/3 | 1/3 | 0/3 |
| N5 | `p(R1,C1)` | 3 | 0/3 | 3/3 | 0/3 | 0/3 |
| N6 | `R0-p(R1,C1)` | 3 | 0/3 | 1/3 | 0/3 | 0/3 |
| N7 | `R0-p(R1,C1)-p(R2,C2)` | 3 | 3/3 | 3/3 | 1/3 | 0/3 |
| N8 | `R0-p(R1,C1)` | 3 | 2/3 | 2/3 | 1/3 | 0/3 |
| N9 | `R0-p(R1,C1)-p(R2,C2)` | 3 | 3/3 | 3/3 | 1/3 | 0/3 |

| population | networks | spectra | top-1 class | top-5 class | canonical |
| --- | ---: | ---: | ---: | ---: | ---: |
| all | 11 | 33 | 16/33 (48.5 %) | 26/33 (78.8 %) | 5/33 (15.2 %) |
| gated | 5 | 15 | 8/15 (53.3 %) | 13/15 (86.7 %) | 2/15 (13.3 %) |
| main | 9 | 27 | 16/27 (59.3 %) | 22/27 (81.5 %) | 5/27 (18.5 %) |
| secondary | 6 | 18 | 8/18 (44.4 %) | 13/18 (72.2 %) | 3/18 (16.7 %) |

The point that matters: adding N6–N9 and the N1_1/N1_2 variants does **not**
raise the estimate. The all-network top-1 class rate is 16/33 = 48.5 %; the
main nine (N1–N9) are 16/27 = 59.3 %, the gated five 8/15 = 53.3 %, and the
secondary six 8/18 = 44.4 %. The N1_1/N1_2 variants (both 0/3) pull the
all-network estimate down. The set choice is itself a researcher degree of
freedom; it must be fixed before a test, not after.

## 2. Statistical weights, not a single percentage

The unit is the network (11 networks, 3 replicates each), because the protocol
says the replicates are not independent. A hierarchical beta-binomial model
`k_i ~ Binomial(3, p_i)`, `p_i ~ Beta(mu*kappa, (1-mu)*kappa)` gives the
posterior for `mu`, the expected rate for a new network from the same
(assumed exchangeable) population. The table gives the posterior mean and
95 % credible interval, and the posterior-predictive probability that a new
15-spectrum test (5 networks × 3) reaches a candidate gate.

| endpoint | population | mean mu | 95 % CI | P(pass 15 at 50 %) | P(pass 15 at 75 %) | P(pass 15 at 83 %) | P(pass 15 at 90 %) |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |
| top-1 class match | all | 49.3 % | 26.5 %–72.1 % | 48.5 % | 12.3 % | 5.6 % | 3.3 % |
| top-1 class match | gated | 54.4 % | 24.8 %–82.4 % | 57.7 % | 18.4 % | 10.1 % | 5.8 % |
| top-1 class match | main | 58.7 % | 33.9 %–80.9 % | 66.3 % | 22.3 % | 12.2 % | 6.8 % |
| top-1 class match | secondary | 44.1 % | 15.7 %–74.6 % | 40.3 % | 11.5 % | 5.1 % | 3.3 % |
| top-5 class match | all | 75.7 % | 57.0 %–89.7 % | 93.2 % | 52.0 % | 34.9 % | 19.3 % |
| top-5 class match | gated | 77.9 % | 50.5 %–94.9 % | 92.4 % | 59.9 % | 43.9 % | 28.6 % |
| top-5 class match | main | 77.1 % | 56.8 %–91.5 % | 94.0 % | 56.3 % | 39.3 % | 22.9 % |
| top-5 class match | secondary | 68.8 % | 42.4 %–89.2 % | 83.4 % | 38.0 % | 24.7 % | 13.5 % |
| top-1 canonical match | all | 19.7 % | 7.5 %–36.2 % | 3.0 % | 0.1 % | 0.0 % | 0.0 % |
| top-1 canonical match | gated | 22.1 % | 4.8 %–49.2 % | 7.6 % | 0.7 % | 0.2 % | 0.1 % |
| top-1 canonical match | main | 23.5 % | 9.1 %–42.3 % | 5.6 % | 0.2 % | 0.1 % | 0.0 % |
| top-1 canonical match | secondary | 23.7 % | 6.9 %–47.8 % | 7.6 % | 0.5 % | 0.2 % | 0.1 % |

Stability across the 11 seeds (the same top-1 in every seed) is 28/33 = 84.8 % overall; gated 13/15, main 23/27, secondary 15/18. The model mean is 80.3 % (95 % CI 63.4 %–92.2 %); P(pass 15 at 75 %) = 64.3 %, at 83 % = 46.8 %, at 90 % = 27.0 %. Stability is not correctness: a stable wrong answer counts as stable.

For the all-network top-1 endpoint, the posterior mean is ~49 % (95 % CI 27–72).
The probability that a new 15-spectrum test passes 75 % is ~12 %; the probability
that it passes 50 % is ~49 %. For top-5, the posterior mean is ~76 % (57–90);
P(pass at 90 %) is ~19 %, at 83 % ~34 %, at 75 % ~52 %. In words: the data are
compatible with a screening tool, not with a tool that names the built network in
three of four cases. A 50/83 gate is not a conservative relaxation; it is a gate
placed at (or slightly above) the observed performance.

## 3. Why the N0 controls do not rescue the measurement-error explanation

| precision resistor | sweeps | max abs(Z) error | at | max phase | at |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 11.4 Ω | 3 | 11.96 % | 100000.0 Hz | 3.91° | 100000.0 Hz |
| 100.6 Ω | 3 | 2.90 % | 86.9 Hz | 0.46° | 49.4 Hz |
| 1000.0 Ω | 3 | 0.76 % | 49.4 Hz | 0.12° | 99999.9 Hz |
| 9970.0 Ω | 3 | 1.11 % | 99999.9 Hz | 1.72° | 24420.5 Hz |
| 99700.0 Ω | 3 | 5.80 % | 56898.6 Hz | 11.73° | 99999.9 Hz |

Open circuit: C = 2.30e-10–5.41e-10 F over 3 sweeps.

The bank contains 3 open sweeps and 15 precision-resistor sweeps. It does **not**
contain `short`, `comp` (component alone) or `repeat` rows, so those controls from
the laboratory plan cannot be analysed. If the raw exports exist, they must be
imported into the bank first; they are not part of this run tree.

| network | characteristic f (Hz) | nearest precision R | signed |Z| error | phase error |
| --- | --- | ---: | --- | --- |
| N1 | 155.1 | 1000.0 Ω | -0.64 % | -0.00° |
| N1_1 | 15.7 | 9970.0 Ω | -0.87 % | -0.04° |
| N1_2 | 15.7 | 9970.0 Ω | -0.87 % | -0.04° |
| N2 | 163.6 | 9970.0 Ω | -0.76 % | +0.00° |
| N3 | 157.6 | 100.6 Ω | -2.32 % | +0.04° |
| N4 | 15.5, 1632.2 | 1000.0 Ω | -0.64 %, -0.65 % | +0.01°, -0.00° |
| N5 | 15.7 | 9970.0 Ω | -0.87 % | -0.04° |
| N6 | 1633.9 | 1000.0 Ω | -0.65 % | -0.00° |
| N7 | 15.7, 163.4 | 1000.0 Ω | -0.64 %, -0.64 % | +0.01°, -0.00° |
| N8 | 48.6 | 100.6 Ω | -1.35 % | +0.17° |
| N9 | 48.6, 4825.8 | 1000.0 Ω | -0.53 %, -0.67 % | +0.03°, +0.02° |

At the characteristic frequencies of the networks (16 Hz–4.8 kHz), the 1 kΩ and
10 kΩ precision resistors are within ~1 % in |Z| and ~0.1° in phase; the 100 Ω
resistor is within ~2–3 %. The 11.4 Ω resistor is ~10 % off, but no gated network
uses it; N8/N9 use 28.9 Ω, between the 11.4 Ω and 100.6 Ω controls, and still match
2/3 and 3/3. The error magnitude therefore does not predict failure. The low-frequency
extra arcs of N1_1/N1_2/N5 (10 ms RC) and the failure of N3/N6 (1 kΩ arc) are **not**
explained by the measured instrument error at those frequencies. The N0 controls are
an upper bound that includes the resistor tolerance, not a clean instrument calibration;
the paper should say so.

The more consistent pattern is topological: the two-arc networks N4, N7 and N9
are 9/9 in top-1 class; the one-arc networks are 7/24. The engine tends to add a
series inductance, a CPE or an extra arc to a single arc, and the class match
does not survive. That is a model-selection bias, not only a measurement-chain
artifact.

## 4. Non-inferiority margins

If the gate is to be relaxed, the defensible route is a single non-inferiority
margin relative to the development performance (top-1 79.5 %, top-5 93.0 %),
not two unrelated post-hoc numbers. The table gives the gate and the posterior
predictive probability of passing a new 15-spectrum test.

| margin | Q1 gate | P(pass Q1) | Q2 gate | P(pass Q2) |
| ---: | ---: | ---: | ---: | ---: |
| 0 pts | 79.5 % | 12.4 % | 93.0 % | 19.6 % |
| 5 pts | 74.5 % | 12.5 % | 88.0 % | 19.5 % |
| 10 pts | 69.5 % | 18.4 % | 83.0 % | 35.1 % |
| 15 pts | 64.5 % | 26.2 % | 78.0 % | 52.5 % |
| 20 pts | 59.5 % | 38.9 % | 73.0 % | 67.3 % |
| 25 pts | 54.5 % | 39.2 % | 68.0 % | 66.9 % |
| 30 pts | 49.5 % | 48.8 % | 63.0 % | 79.1 % |

The post-hoc 50 %/83 % pair corresponds to a 29.5-point drop for Q1 and a
10-point drop for Q2. Those are not the same claim. A coherent choice is, for
example, a 10-point margin: Q1 69.5 %, Q2 83 %. Under the all-network model,
the probability of passing Q1 at 69.5 % is low; the probability of passing Q2
at 83 % is about one in three. The data cannot support a 10-point non-inferiority
claim for Q1.

## 5. What this means for the paper

* The frozen verdict is FAIL. That is a fact about the pre-registered test; it
  should not be replaced by a post-hoc pass.
* The all-network re-analysis makes the top-1 result weaker, not stronger: 48.5 %
  (16/33), with only 5 of 11 networks matching in the majority of replicates.
* The top-5 result is the robust one: 26/33 = 78.8 %, 9/11 network majorities;
  it is compatible with a screening claim, not with a 90 % shortlist guarantee.
* The exact (canonical) topology is 5/33 = 15.2 %, with no network matching in the
  majority of its replicates. The 53 % headline is a *class* match that accepts
  lead inductance and lossy capacitors; it is not the built topology.
* Q3 0/33 is a safety result with an upper 95 % bound of 10.4 %, and the engine
  reached a selection state on only 1 of 33 spectra. It is not evidence of
  accuracy; it is evidence of caution.
* If the authors want a prospective pass, the only clean route is a new
  pre-registered test on a held-out set of networks, with the unit of analysis
  fixed at the network, a single non-inferiority margin, and enough networks
  for the margin (not 5). Re-analysing the opened test is exploratory.

## 6. Reproduction

```bash
python3 scripts/test7/restats.py --run /path/to/test7-open \
  --out paper/evidence/test-7-reanalysis --figures paper/figures/test7-reanalysis
```

The run tree is the one written by `scripts/test7/lab.py open` (33 spectra × 11
seeds). The frozen evidence in `paper/evidence/test-7/` is not modified.
