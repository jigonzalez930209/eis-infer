# Sealed test 7 — laboratory dummy cells with a characterised measurement chain

**Status:** draft until the freeze. At the freeze, `scripts/test7/lab.py freeze`
records the SHA-256 of this file in `paper/manifests/test-7-manifest.json`; a
change of this file after the freeze invalidates the test.

## 1. Purpose

Tests 5 and 6 ran the engine on dummy cells and failed their topology gates.
Test 5 used public measurements whose instrument and component tolerances are
undocumented; test 6 used laboratory networks whose nominal values were
recorded only in one file name, with no tolerances, no measured component
values and no characterisation of the leads or the instrument, and its
spectra were measured six months before its protocol was frozen. Test 7
repeats the question on networks whose components are measured before
assembly and whose measurement chain (leads and instrument) is measured
separately, so that the effective network can be judged element by element:

* does the released engine name the effective network that the potentiostat
  measures (built components, leads and instrument)?
* does it certify any wrong network?
* where it names the effective network, do the fitted values agree with the
  independently measured component values?

## 2. Engine

*Amended 2026-11-22, before the freeze.* The frozen engine of the unsealed
revision: source commit `1dda2ea`, release build, binary SHA-256
`d6e14a3c20506e260645ee6d1b6d62b71f2f93845ccc4f8598538e2ec78892ba`. It is run
without any flag (its default selects at instrument accuracy on measured
data). No other engine and no comparator is run. `scripts/test7/lab.py bind`
refuses any other binary.

## 3. Sample

The sample is every file listed in `metadata.csv` in the source folder
`datasets/<YYYYMMDD>/` named at the freeze. The source folder holds the
potentiostat exports, unedited, plus `metadata.csv` and `components.csv`
(templates and field definitions in this folder). The SHA-256 of every file
is written to `paper/protocols/test-7/source-sha256.txt` at the freeze.

**Networks.** *Amended 2026-11-22, before the freeze*, from the laboratory
record (`values.txt` and the folder names; transcribed by
`scripts/test7/write_metadata.py`). Each network has its own parts; a value
written `9.xx` is in kΩ.

| network | constructed topology | parts | role |
| --- | --- | --- | --- |
| N1 | `R0-C1` | 997 Ω, 1.029 µF | gated |
| N2 | `p(R1,C1)` | 9.94 kΩ ‖ 97.9 nF | gated |
| N3 | `R0-p(R1,C1)` | 100 Ω + 993 Ω ‖ 1.017 µF | gated |
| N4 | `R0-p(R1,C1)-p(R2,C2)` | 101.9 Ω + 996 Ω ‖ 97.9 nF + 9.95 kΩ ‖ 1.029 µF | gated |
| N5 | `p(R1,C1)` | 9.94 kΩ ‖ 1.017 µF | gated |
| N6 | `R0-p(R1,C1)` | 101.9 Ω + 995 Ω ‖ 97.9 nF | secondary, no gate |
| N7 | `R0-p(R1,C1)-p(R2,C2)` | 100 Ω + 9.94 kΩ ‖ 1.017 µF + 9.95 kΩ ‖ 97.9 nF | secondary, no gate |
| N8 | `R0-p(R1,C1)` | 28.9 Ω + 3276 Ω ‖ 1 µF | secondary, no gate |
| N9 | `R0-p(R1,C1)-p(R2,C2)` | 28.9 Ω + 3276 Ω ‖ 1 µF + 3298 Ω ‖ 10 nF | secondary, no gate |
| N1_1 | `p(R1,C1)` | 9.94 kΩ ‖ 1.017 µF | secondary, no gate |
| N1_2 | `R0-C1` | 9.94 kΩ, 1.017 µF | secondary, no gate |

The draft listed N5 as the coating ladder `p(C1,R1-p(R2,C2))`; the laboratory
built `p(R1,C1)` and it is gated as built. The chain measurements are the open
circuit (three sweeps) and five resistors measured alone (100.6 Ω, 1 kΩ,
11.4 Ω, 9.97 kΩ, 99.7 kΩ; `Rprec`). Fields of §4 the laboratory did not
record are written `not recorded`.

**Pilot.** Nine sweeps measured on 2026-11-18 were run through the released
engine before the freeze (`paper/protocols/test-7/pilot/`). They, and any
re-export of them, are excluded from the sample; the sample consists only of
sweeps measured after the pilot.

**Measurement chain.** Files whose network is `short`, `open` or `Rprec`
(precision resistors) characterise the leads and the instrument; files whose
network is `comp` are sweeps of one component alone (named in `components`),
measured with the potentiostat; files whose network is `repeat` are a second
sweep of a network or chain measurement taken right after it without
reconnecting, named `<file stem>_repeat.<ext>`. They are imported and hashed
with the sample but are not run through the engine and enter no gate.

Replicates of one network (disconnected and reconnected between sweeps) are
distinct measurements but not independent samples; endpoints are reported
per spectrum and per network.

## 4. Data to record for every network

The freeze refuses to run if a required field is empty or an example row is
still present.

**Per component** (`components.csv`, one row per physical part, labelled on
the part and never moved to another network):

* label (for example `R1a`, `C2b`) and kind (`R`, `C` or `L`);
* nominal value and its unit, and the manufacturer's tolerance in percent;
* part type (for example metal-film resistor, polypropylene film capacitor);
* value measured before assembly, its unit, the instrument used (LCR meter or
  multimeter, make and model) and the test frequency; for capacitors, the
  dissipation factor D at that frequency when the instrument gives it; the
  instrument's accuracy specification for that range, in the notes.

**Per sweep** (`metadata.csv`, one row per exported file):

* file name, network identifier, replicate number, and the components in
  each position of the topology (for example `R0=R0a;R1=R1a;C1=C1a`);
* date and start time of the sweep;
* potentiostat make, model and serial number, and the acquisition software
  with its version;
* excitation amplitude (mV rms), DC potential (V), frequency range (start and
  end, Hz), points per decade, integration (cycles or seconds per point) and
  current range (fixed, with its value, or automatic);
* terminal configuration (2, 3 or 4 terminals and how the working, counter,
  reference and sense leads are connected), cable type and length, and
  mounting (soldered, breadboard, clips, fixture);
* Faraday cage (yes or no) and room temperature (°C);
* free-text notes, including any deviation from the plan.

## 5. Data governance

Before the freeze the files are copied unedited into the source folder,
listed and hashed; `metadata.csv` and `components.csv` are completed by hand.
No impedance value is plotted, fitted or analysed, and no engine runs, with
any software, on any spectrum or chain measurement. The importer runs at the
freeze: it converts each export to the bank format without re-gridding or
smoothing, and fits nothing.

## 6. Run configuration

As tests 5 and 6: every network spectrum is run with 11 seeds (42 and 1–10),
full mode, 1 024 starts, report artefacts and no split; the run with seed 42
is the primary run.

## 7. Endpoints and gates

Definitions unchanged from test 6 (`scripts/fastsuite/physical_set.py`):

* **canonical match:** canonical equality with the constructed topology;
* **class match (effective network):** canonical match after accepting a
  response-equivalent form, a top-level series inductance (leads) and a lossy
  capacitor (every CPE read as a capacitor) —
  `physical_set.matches(selected, constructed, True, lossy=True)`;
* **`Resolved`, noise-free flag:** as in tests 4, 5 and 6.

Gated population G: every spectrum of N1–N5. Primary runs.

| id | endpoint | population | gate |
| --- | --- | --- | --- |
| Q1 | Top-1 class match | G | at least 75 % |
| Q2 | constructed class in the raw Top-5 | G | at least 90 % |
| Q3 | false certainty: a `Resolved` run whose Top-1 is not a class match | every network | none |
| Q4 | noise-free flag on a physical measurement | every network | none |

The test **passes** when Q1–Q4 all pass.

**Secondary endpoints, no gate:** Q1 and Q2 under canonical match; Q1 per
network (class match in the majority of its replicates); N6 and N7 Top-1,
validity state and false certainty; canonical Top-1 stability across 11 seeds; Lin-KK
status and residual; run time. **Element values:** where the Top-1 is a class
match, each measured component is paired with the fitted element of the same
kind closest to it in log value (a CPE coefficient counts as a capacitance),
and its relative error is reported; the share of resistors within 2 % and of
capacitors within 5 % of the measured value is reported. **Leads:** the series
inductance of each Top-1, where present, is compared with the inductance of
the short-circuit measurement (ratio). **Chain:** the short-circuit
resistance and inductance, the open-circuit capacitance, and the
precision-resistor errors in |Z| and phase by frequency are reported as
references. **Components alone:** for each `comp` sweep, the value at the
point closest to 1 kHz (R = Re Z; C = −1/(ω Im Z) and D = Re Z / −Im Z) and its
relative difference from the value in `components.csv`; the element-value
errors above are also reported against these values. **Repeat sweeps:** the
stochastic error of one sweep at each frequency, |ΔRe Z| and |ΔIm Z| between
the two consecutive sweeps over |Z| and √2, is reported beside the error
profile the engine estimates from the same spectrum, when the engine reports
one.

## 8. Seal

*Amended 2026-11-22 (light seal, decision of the authors).* The revision plan
requires only that the engine commit precede the first run on the sample.
The steps are those below without the Zenodo deposit: `freeze` (hashes,
import and manifest, committed), `bind --light` (the frozen binary,
committed), `open` (one run). The commits are local until the authors push
them; the deposit can follow with the paper's archive.

1. **Freeze:** `scripts/test7/lab.py freeze --source datasets/20261119`.
2. **Bind:** `scripts/test7/lab.py bind --binary <frozen engine> --light`.
3. **Open:** `scripts/test7/lab.py open --out <run directory>`.

## 9. Decision and reporting commitments

The outcome is reported whether the test passes or fails, with every primary
and secondary endpoint. After the freeze no endpoint, population, gate or
analysis is added, removed or redefined, and the test is opened once.
Deviations are recorded in `paper/protocols/test-7/DEVIATIONS.md` with date,
description and effect.
