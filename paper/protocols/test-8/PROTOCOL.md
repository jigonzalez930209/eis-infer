# Sealed test 8 — prospective test of the declared-accuracy rule

**Status:** draft, not frozen. Before any spectrum of the sample is measured,
this file, `LAB_PLAN.md` and the analysis script are deposited on OSF (or
Zenodo) as a public, time-stamped registration, and the deposit DOI and the
SHA-256 of each file are recorded in `paper/manifests/test-8-manifest.json`.
A change after the deposit invalidates the test.

## 1. Purpose

Test 7 failed its pre-registered accuracy criteria (built class in 8 of 15
gated spectra) at the default declared accuracy of 0.3 %. A post-hoc
reanalysis of the same spectra found that a declared accuracy read from the
measurement made the built topology the selected circuit in 33 of 33 spectra
(`paper/evidence/accuracy-window/`). Because the rule and its factor were set
after those spectra were seen, that result is a hypothesis. Test 8 tests it on
networks and sessions that did not exist when the rule was set:

* with the accuracy declared by the rule of §6, fixed here, does the engine
  select the built class on new laboratory networks?
* does it commit to any wrong network, including on networks with inductive,
  constant-phase and diffusive elements, where the rule may hide real
  structure (objection 2 of `paper/audits/REVIEWER_OBJECTIONS.md`)?
* do the two selections, at the default accuracy and at the rule's accuracy,
  agree, and is the agreement informative of correctness?

## 2. Engine

Source commit `be536a4`, the engine of the paper. The binary built at the
freeze is recorded by SHA-256 in the manifest; no other binary is run.

## 3. Sample

Networks built after the deposit, none of them measured before it. Each
network is measured in three consecutive sweeps.

| group | networks | purpose |
| --- | --- | --- |
| A — RC | 6 networks: `R-C`, `R-p(R,C)`, Randles without diffusion, two arcs `R-p(R,C)-p(R,C)` (time constants one and three decades apart), nested `R-p(C,R-p(R,C))` | replication of test 7 on new components |
| B — L | 4 networks with a series inductor (10–100 µH) at the top level and inside one branch | the LC failures of the reanalysis (3 of 7 wrong commitments) |
| C — CPE | 3 networks with a physical constant-phase element (a porous carbon or a commercial fractal capacitor characterised beforehand by its own sweep) | a distributed element the rule may absorb |
| D — diffusion | 2 cells: 5 mM ferro/ferricyanide in 0.1 M KCl on a Au disk at the formal potential, one with and one without stirring | genuine Warburg structure (Randles with W) |

Group D has no recorded built network beyond `R-p(C,R-W)`; its endpoint is
whether the Warburg element survives the rule (§7, Q5).

## 4. Measurement chain

In **every session**, before the first and after the last network:
open circuit, short circuit and the resistors 10 Ω, 100 Ω, 1 kΩ, 10 kΩ and
100 kΩ. Every resistor and capacitor of every network, and every standard, is
measured with an LCR meter (model and calibration date recorded) at 100 Hz,
1 kHz and 10 kHz before assembly. Amplitude, cable lengths, cell temperature,
Faraday cage and instrument firmware are recorded in `metadata.csv`.

## 5. Data governance

Potentiostat exports are kept unedited. The source folder, `metadata.csv`
and `components.csv` are hashed at the freeze of the measured data (step 3 of
§8), before any engine run.

## 6. Run configuration and the rule

Each spectrum is run twice, full mode, seed 42, no uncertainty analysis:

1. **default:** no flag (declared accuracy 0.3 %);
2. **rule:** chain de-embedded with the fixture fitted to the 1 kΩ, 10 kΩ and
   100 kΩ standards of the same session (`eis calibrate-standard`), and
   `--accuracy-floor a --instrument-accuracy=a --accuracy-all-candidates` with
   `a = max(1 %, 3 × ε_KK)`, ε_KK the Lin-KK relative residual of the
   spectrum as the engine reports it before any circuit is fitted.

The factor 3 and the floor of 1 % are fixed by this protocol and are not
changed by any result, including the factor sensitivity of
`paper/evidence/accuracy-window/factor-sensitivity.json`.

## 7. Endpoints and gates

Definitions of test 7 (`physical_set.matches`, class and canonical match).
Gated population G: every spectrum of groups A, B and C, rule runs.

| id | endpoint | population | gate |
| --- | --- | --- | --- |
| Q1 | built class selected | G | Wilson 95 % lower bound at least 70 % |
| Q2 | built class among the five best | G | at least 90 % |
| Q3 | wrong commitment (selection state, selected circuit not the built class) | every rule run | at most 1 |
| Q4 | wrong commitment | group B | none |
| Q5 | a Warburg element (W, Wo or Ws) in the selected circuit | group D | in both cells |

The test **passes** when Q1–Q5 all pass.

**Secondary, no gate:** Q1–Q3 for the default runs; agreement between the
default and the rule selections and the accuracy of each when they agree and
when they differ; canonical match; per group; element values against the LCR
values (resistors within 2 %, capacitors within 5 %); the chain floor of each
session and its drift between the start and the end of the session.

## 8. Seal

1. **Deposit** this protocol, `LAB_PLAN.md` and the analysis script on OSF;
   record the DOI and hashes; commit.
2. Measure. **Freeze** the source folder (hashes, commit) before any run.
3. **Bind** the binary (hash, commit).
4. **Open** once and report.

## 9. Reporting commitments

The result is reported whether the test passes or fails, with every endpoint.
After the deposit no endpoint, population, gate or analysis is changed;
deviations go to `DEVIATIONS.md` with date, description and effect.
