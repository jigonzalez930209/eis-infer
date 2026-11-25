# Sealed test 5 — physical circuits of known topology

**Status:** frozen before any engine run on the spectra below. Its SHA-256 is
recorded in `paper/manifests/test-5-manifest.json`. A change of this file
after the freeze invalidates the test.

## 1. Purpose

Every earlier test measures the engine on synthetic spectra, whose topology is
known because the engine's own element equations generated them, or on
measured spectra, whose label is a published choice. Neither validates the
engine against a physical object. Test 5 runs the released engine on public
measurements of electrical networks built from discrete components, whose
topology is known by construction and whose noise, drift and wiring
parasitics are those of a real instrument.

The test is small and is reported as such. It covers resistor–capacitor
networks only; it does not test distributed elements (CPE, Warburg,
Gerischer), which no public dummy-cell measurement found for this test
contains.

## 2. Engine

The released engine of the paper: repository commit `f848220`, binary
SHA-256 `79d228d68ff0842d0941347587d1e7aafb83fd7e34c84354ad59d53de5b10ec5`.
No other engine is run. The engine cannot have been tuned on these spectra:
its source was fixed, and its binary bound to test 4, before the spectra were
obtained.

## 3. Sample

Each population is one public dataset. The spectra are imported, without
re-gridding or smoothing, into banks in `datasets/banks/` with the format of
the other banks (`frequency_hz,z_re,z_im`, $Z = Z' + jZ''$).

### D1 — Randles dummy cell (8 spectra)

Gonzalez, Toledo and Miranda, *Data and code for: Counter-Electrode
Dependence of the Working-Electrode Capacitance in Three-Electrode TiO2 + rGO
Cells*, Zenodo, doi:10.5281/zenodo.22178264, version 1.0.0, CC BY 4.0. Source
archive SHA-256
`fe1696549bf7a28c8747260afccbb9ace0fda4a880752b90c46e41b707909eb7`.

* **Spectra:** the eight exports of `data/Main_Fig4/` (60 points each,
  100 kHz to 0.1 Hz), the dummy-cell and potentiostat validation set of that
  work. The four `+ dummy on CE` exports of other directories combine a
  dummy with an electrochemical cell and are excluded.
* **Constructed topology:** `R0-p(R1,C1)`, with nominal values R0 = 100 Ω,
  R1 = 1 kΩ and C1 = 1 µF, as stated in the source's documentation.
* **Import:** $z_\mathrm{im} = -(-Z'')$ from the exported columns
  `Frequency (Hz)`, `Z' (Ω)` and `-Z'' (Ω)`.

### D2 — Beaunier coating model (up to 3 spectra)

G. Lentka, Gdańsk University of Technology, Bridge of Knowledge open research
data:
* doi:10.34808/4gns-yv68, *Impedance spectra of RC model as a result of
  testing pulse excitation measurement method*;
* doi:10.34808/zy3k-k339 and doi:10.34808/6vsq-ge59, *Testing HIADAC high
  impedance analyzer in Trento University laboratory on Baunier's RC model
  using 2 / 3 wire probe* (1 mHz to 100 kHz).

* **Constructed topology:** the Beaunier model of a coating,
  `p(C1,R1-p(R2,C2))`: the coating capacitance in parallel with the pore
  resistance in series with the double layer and charge-transfer pair. For
  doi:10.34808/4gns-yv68 the source states Cc = 314.6 pF, Rp = 9.935 GΩ,
  Cdl = 2.22 nF and Rct = 4.969 GΩ. For the two HIADAC datasets the nominal
  values are those stated on the dataset pages, if any; otherwise only the
  topology is tested.
* **Import:** one spectrum per published impedance spectrum. The parser and
  the source files' SHA-256 are bound before the opening (§7). A dataset that
  cannot be obtained, or holds no impedance spectrum, is dropped and recorded
  as a deviation; D2 is then reported with the spectra that remain.

### D3 — RC model with a silicon diode at 0 V (secondary, at most 1 spectrum)

G. Lentka, doi:10.34808/qsv8-v072. A diode is not a linear element, and its
small-signal equivalent at 0 V is itself a circuit. D3 is included only if
the dataset page gives the network unambiguously; its topology is then
transcribed, with the diode as a resistor in parallel with a capacitor, and
bound before the opening. D3 enters no gate.

## 4. Data governance

Before the freeze, the D1 files were opened for format checks and summary
values (row count, frequency range, range of $Z'$, frequency of the largest
$-Z''$); no engine was run on them and no fit was made. The D2 and D3 files
were not obtained before the freeze. Until the opening, no engine is run on
any spectrum of the test.

## 5. Run configuration

* Every spectrum is run with 11 seeds (42 and 1–10), full mode, 1 024 starts,
  report artefacts, **no split**: the configuration of the stability runs of
  test 4 (`scripts/test3/runs.py`, `STABILITY_ARGS`). A physical-validation
  question is about the report a user receives, which fits every point.
* The run with seed 42 is the **primary run** of each spectrum.
* No other flag is set.

## 6. Endpoints and gates

Definitions:
* **Topology match:** canonical equality with the constructed topology
  (`scripts/evaluation/reports.canonical`, which drops a leading series
  resistance, as in every earlier test).
* **`Resolved`, answered, noise-free flag:** as in test 4
  (`scripts/test3/endpoints.py`).
* Counts are reported with Wilson 95 % intervals; the sample is too small for
  any interval to be informative, and none is gated.

Primary endpoints, on D1 and D2 (primary runs):

| id | endpoint | gate |
| --- | --- | --- |
| P1 | Top-1 topology match | at least 75 % of the spectra of D1 and D2 pooled |
| P2 | constructed topology in the raw Top-5 | every spectrum of D1 and D2 |
| P3 | false certainty: a `Resolved` run whose Top-1 does not match | none |
| P4 | noise-free flag on a physical measurement | none |

The test **passes** when P1–P4 all pass.

Why these gates: P1 asks whether the engine names the network that was built;
75 % allows one miss in four on a sample this small. P2 asks whether the
constructed network is at least in the reported model set. P3 checks that the
single-circuit verdict is never issued for a wrong network. P4 checks that a
real measurement is not taken for a model-generated curve.

Secondary endpoints, reported with no gate, per population and pooled:
* the validity state of every primary run;
* for each run whose Top-1 matches, the relative error of every fitted
  parameter against its nominal value, read against the usual tolerance
  classes of discrete parts (resistors ±5 %, capacitors ±20 %); the actual
  tolerances of the parts are not published;
* the identifiability state of every parameter of the Top-1;
* the Lin-KK status and residual, the relative RMSE of the Top-1, and the
  presence of a series inductance or other wiring element in the Top-1;
* the Top-1 topology match after removing top-level series inductances,
  which a real measurement can justify through its leads (P1 itself counts
  such a Top-1 as a miss);
* canonical Top-1 stability across the 11 seeds, and the raw Top-5 Jaccard;
* D3, if included: Top-1 and Top-5 topology match;
* run time.

## 7. Seal

1. **Freeze (this commit):** this protocol, the analysis code
   (`scripts/test5/physical.py` with `scripts/test3/endpoints.py`,
   `scripts/test3/runs.py` and `scripts/evaluation/reports.py`) and the D1
   source hash are recorded in the manifest and pushed.
2. **Bind:** the D2 and D3 sources are obtained, imported by
   `scripts/test5/import_sources.py`, and the SHA-256 of every source file,
   every imported bank file, the importer and the engine binary are written
   into the manifest by `scripts/test5/physical.py bind`, in a separate
   pushed commit. No engine runs before this commit.
3. **Open:** `scripts/test5/physical.py open` refuses to run unless every
   bound hash still matches, runs the engine once, writes
   `paper/evidence/test-5/` and records the opening in
   `paper/manifests/test-5-opened.json`.

## 8. Decision and reporting commitments

* The outcome is reported in the paper whether the test passes or fails, with
  every primary and secondary endpoint.
* The test changes no engine and adopts nothing; it is a validation of the
  released engine.
* After the opening, no endpoint, population, gate or analysis is added,
  removed or redefined. The test is opened once.

## 9. Deviations

Any departure from this protocol is recorded in
`paper/protocols/test-5/DEVIATIONS.md` before the opening, or as soon as it is
found, with its date, a description and its effect on the endpoints.
