# Test 8P — blind test of the declared-accuracy rule on public measured networks

**Status:** frozen at the commit that adds this file, before any file of the
sources below was downloaded. The registration is the public commit on
GitHub (no OSF deposit). A change after this commit invalidates the test;
deviations go to `DEVIATIONS.md` in this folder with date, description and
effect.

## 1. Purpose and standing

Test 7 failed its pre-registered accuracy criteria at the default declared
accuracy (0.3 %). A post-hoc reanalysis found that the rule
`a = max(1 %, 3 × ε_KK)` (ε_KK the Lin-KK relative residual of the spectrum)
made the built topology the selected circuit in 32 of 33 uncalibrated
laboratory spectra. The rule and its factor were set after those spectra
were seen, so that result is a hypothesis.

Test 8P tests the rule, unchanged, on measured networks of known topology
from other laboratories and instruments that the engine and its developers
have never analysed. It is a **blind external test**, not a prospective test
of networks built after the rule: the spectra existed before the rule was set
but none of them was downloaded, plotted or run before this protocol was
frozen. The laboratory test 8 (`paper/protocols/test-8/`) remains the
prospective test; 8P does not replace it.

## 2. Engine

Source commit `be536a4`, the engine of the paper. Binary SHA-256
`ed3fdea1121aec9d206af82ad39eb9911e19116f99400559f87665c0e2486209`
(the build of the robustness analyses of Section S10). No other binary is run.

## 3. Sources

Selected from documentation only (record descriptions and README files),
before download. The archives are verified against the MD5 published by
Zenodo; a mismatch excludes the source.

| id | record | file | MD5 (Zenodo) | instrument | documented content |
| --- | --- | --- | --- | --- | --- |
| P1 | 10.5281/zenodo.24483084 (Gulyás, 2026-11-23, CC BY 4.0) | `EIS artefacts 001.zip` | `9beff7ba6d48d554183d0f7a76049f8f` | Gamry 1010E | "dummy4" circuit (Gamry Universal Dummy Cell 4) and a Samsung 25R Li-ion cell, potentiostatic and galvanostatic, two Faraday cages |
| P2 | 10.5281/zenodo.23259842 (Aouichak et al., 2026-10-08, CC BY 4.0) | `Impedance measurements.zip` | `05f372aa5a13ab48a069bf5c0c765116` | impedance analyser, 40 Hz – 110 MHz, 801 points; VNA E5071C | single R, C, L components; series and parallel RC, RL, LC, RLC networks and composite circuits with documented topology and nominal values |
| P3 | 10.5281/zenodo.22973936 (Zarkasi et al., 2026-09-26, data CC BY 4.0) | `zarkasi9191/ElectroCore-MethodsX-data-v1.0.1.zip` | `03d9ea5cd36ac40955a7baa618c55a95` | AD5941-based analyser, 10 Hz – 100 kHz | dataset A `Rs-(R1‖C1)`, dataset B `Rs-(R1‖C1)-(R2‖C2)` (components measured), equimolar ferri/ferrocyanide 10, 15 and 20 mM |

Excluded before download, because the engine has analysed them: the public
dummy cells of PH (zenodo.22178264 and the Lentka datasets).

## 4. Sample and ground truth

The built topology of each spectrum is read from the source's documentation
(README, file names, file headers, the UDC4 manual) and written to
`truth.csv` before any engine run. No spectrum is plotted or fitted to
decide its truth or its inclusion.

| group | spectra | built topology |
| --- | --- | --- |
| A — RC | P1: every EIS spectrum of the dummy4 circuit (the Samsung cell and non-EIS files excluded); P2: every impedance-analyser spectrum of a network without inductors; P3: datasets A and B | P1: `R-p(R,C)` (UDC4 EIS section: 200 Ω, 3.01 kΩ ‖ 1 µF); P2: the documented topology; P3: `R-p(R,C)` and `R-p(R,C)-p(R,C)` |
| B — L | P2: every impedance-analyser spectrum of a network with at least one inductor | the documented topology |
| C — CPE | none (no public measured constant-phase element with an independent characterisation was found) | not covered |
| D — diffusion | P3: the three ferri/ferrocyanide spectra | Randles with a Warburg element |

Rules fixed here:

* P2: only impedance-analyser files (not the VNA reflection files); single
  components (one element) are excluded; frequencies above 1 MHz are
  dropped before the run (the library has no self-resonance elements of
  the components); networks whose documented topology is not stated are
  excluded and listed.
* P1: a file whose header or name does not identify the dummy circuit or the
  cell unambiguously is excluded and listed.
* P3: only the measured columns are used; the fitted columns of the
  exports are not read.
* A topology outside the engine library is kept: on it, every commitment is
  wrong.
* The readers that convert the exports to the engine's CSV are written after
  download, from the file formats and documentation, and committed with
  `truth.csv` and the SHA-256 of every converted spectrum (**freeze**) before
  any engine run.

## 5. Run configuration and the rule

Each spectrum is run twice, full mode, seed 42, no uncertainty analysis, no
calibration (none of the sources measured standards in the same session):

1. **default:** no flag (declared accuracy 0.3 %);
2. **rule:** `--accuracy-floor a --instrument-accuracy=a --accuracy-all-candidates`
   with `a = max(1 %, 3 × ε_KK)`, ε_KK = `lin_kk.relative_rms` of the
   default run of the same spectrum.

The factor 3 and the floor 1 % are those of `scripts/paper/accuracy_window.py`
(`RULE_FACTOR`, `RULE_MINIMUM`) and are not changed by any result.
Analysis: `scripts/paper/test8_public.py`, frozen with this protocol.

## 6. Endpoints and gates

Class match as in test 7 (`physical_set.matches(selected, built,
equivalent=True, lossy=True)`: response-equivalent forms, a top-level series
inductance read as leads, a CPE read as a capacitor). A selection state is
`stable_selection`, `ambiguous_selection` or `no_consensus`.

Gated population G: every spectrum of groups A and B, rule runs.

| id | endpoint | population | gate |
| --- | --- | --- | --- |
| Q1 | built class selected | G | Wilson 95 % lower bound at least 70 % |
| Q2 | built class among the five best | G | at least 90 % |
| Q3 | wrong commitment (selection state on a circuit that is not the built class) | every rule run of A, B and D | at most 1 |
| Q4 | wrong commitment | group B | none |
| Q5 | a Warburg element (W, Wo or Ws) in the selected circuit | group D | every spectrum |

The test **passes** when Q1–Q5 all pass. Group C is reported as not covered;
it does not pass or fail.

**Secondary, no gate:** Q1–Q3 for the default runs; per source and per
group; agreement between the default and the rule selections and the class
match of each when they agree and when they differ; canonical match;
noise-free flags; for P3, element values against the measured component
values.

## 7. Seal

1. **Register:** commit and push this protocol and the analysis script.
2. **Download** the three archives, check the MD5, write the readers and
   `truth.csv`, hash the converted spectra; commit and push (**freeze**).
3. **Open** once: run, score, report.

## 8. Reporting commitments

The result is reported whether the test passes or fails, with every
endpoint, in the supplement, labelled as a blind external test. After the
registration no endpoint, population, gate or analysis is changed.
