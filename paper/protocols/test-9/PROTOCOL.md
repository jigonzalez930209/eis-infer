# Test 9 — prospective test on ferricyanide at a glassy-carbon and a gold disc

**Status:** frozen at the commit that adds this file, the importer, the
analysis script and the imported bank, before any engine run on these
spectra. No spectrum was plotted or fitted before the freeze; only the file
headers (date, DC potential, frequency range, number of points) were read to
write the populations below. A change after this commit invalidates the test;
deviations go to `DEVIATIONS.md` in this folder with date, description and
effect.

## 1. Purpose and standing

Test 8P left diffusion unresolved on three public ferri/ferrocyanide spectra.
Test 9 asks whether the engine of the paper, at its default configuration,
finds a diffusion element in measured spectra of a redox couple, and whether
the diffusion impedance it reports behaves as the physics requires: inversely
proportional to the concentration at a fixed potential, and to the electrode
area at the same potential. The spectra were measured on 2026-12-10 and
2026-12-11, after the engine was frozen, and the engine has never analysed
them: it is a **prospective test** of the engine.

**Withdrawal.** If a default of the library is changed after this test is
opened, the test is withdrawn: it is not reported as a prospective test, and
its spectra become development data for the changed engine. Nothing else
withdraws it.

## 2. Engine

Source commit `be536a4`, the engine of the paper, built with the opt-in
`--profile-overdispersion` flag (off unless named; Table S13). Binary SHA-256
`b6ed5638259e4a38f84e203d986231e0e45a1da0652c4c8da2d9e574b79a7c1a`. No other
binary is run.

## 3. Sources and sample

Laboratory measurements with the TEQ4Z potentiostat (technique `14-Pot_Z`),
potassium ferricyanide (no ferrocyanide added) at 0, 1, 5, 10, 15 and 20 mM,
every solution in 0.1 M KCl, the blank (0 mM) included. Raw exports in
`datasets/20261210/`, hashed in `source-sha256.txt`. The `.teq4` files are
voltammograms and are not used.

| folder | electrode | group | spectra |
| --- | --- | --- | --- |
| `GC/` | glassy carbon disc, 3 mm diameter | main | 11: 0 mM at 170 mV; 1, 5, 10, 15, 20 mM at 110 and at 170 mV |
| `11au/` | gold disc, 0.8 mm diameter | main | 9: 0 mM at 170 mV; 1 mM at 140 mV; 5 mM at 110 mV; 10, 15, 20 mM at 110 and at 135 mV |
| `gcAntesDeCambiarRE/` | glassy carbon disc, 3 mm, measured on 2026-12-10 with the reference electrode used before it was changed | oldRE (secondary) | 9, three of them from 100 kHz to 1 Hz |

The DC potential of each spectrum is the header field `Vinicial:` (mV
against the reference electrode); the concentration is read from the file
name. Converted by `scripts/test9/import_ferri.py` (the reader of tests 6 and
7, nothing re-gridded or smoothed) into `datasets/banks/ferri-lab-test9/`,
whose spectra are hashed in `spectra.sha256`.

## 4. Populations

Main group (`GC/` and `11au/`, measured on 2026-12-11 with the same reference
electrode):

* **F**: the 18 spectra with ferricyanide (1–20 mM);
* **B**: the 2 blanks (0 mM).

The measurements form two groups of potentials per electrode (GC at 110 and
170 mV; Au at 110 and 135 mV). Comparisons are kept within a potential:

* **series** (T4): one electrode at one potential, at least three
  concentrations: GC at 110 mV (1–20 mM), GC at 170 mV (1–20 mM), Au at
  110 mV (5–20 mM), Au at 135 mV (10–20 mM); Au 1 mM at 140 mV belongs to no
  series;
* **pairs** (T5): GC and Au at the same potential and concentration: 5, 10,
  15 and 20 mM at 110 mV.

The oldRE group is analysed with the same endpoints, reported apart and not
gated.

## 5. Run configuration

Each spectrum is run twice, full mode, seed 42, no uncertainty analysis, no
calibration (no standards were measured in these sessions):

1. **default** (gated): no flag, declared accuracy 0.3 %;
2. **rule** (secondary): `--accuracy-floor a --instrument-accuracy=a
   --accuracy-all-candidates` with `a = max(1 %, 3 × ε_KK)`, ε_KK the Lin-KK
   relative residual of the default run (the rule of test 8P, unchanged).

A **diffusion element** is any of `W`, `Wo`, `Ws`, `Wog`, `Wsg`, `Wsph`; the
Gerischer family is not one. The **diffusion impedance** of a spectrum is the
modulus, at 1 Hz, of the sum of the diffusion elements of the selected
circuit, computed from their fitted parameters (`W`: `(1 − j) σ / √ω`; the
finite and generalised forms as defined in `crates/eis-core/src/element.rs`).
A selection state is `stable_selection`, `ambiguous_selection` or
`no_consensus`. Analysis: `scripts/test9/ferri.py`, frozen with this protocol.

## 6. Endpoints and gates (default runs, main group)

| id | endpoint | population | gate |
| --- | --- | --- | --- |
| T1 | a diffusion element in the selected circuit | F (18) | at least 15 |
| T2 | wrong commitment: a selection state on a circuit without a diffusion element (F) or with one (B) | F and B (20) | at most 1 |
| T3 | no diffusion element in the selected circuit | B (2) | both |
| T4 | slope of ln(diffusion impedance) against ln(concentration), least squares, over the spectra of a series whose selected circuit has a diffusion element (at least three) | series | at least 3 series evaluable, every evaluable slope between −1.5 and −0.5 (physics: −1) |
| T5 | Au over GC diffusion impedance, geometric mean over the pairs where both selected circuits have a diffusion element | pairs | at least 2 pairs, mean between 7.03 and 28.1 (geometric area ratio 14.06, within a factor of 2) |

The test **passes** when T1–T5 all pass.

**Secondary, no gate:** T1–T5 for the rule runs and for the oldRE group;
a diffusion element among the five best; the states and abstention reasons;
Lin-KK residuals and status; the Au/GC ratios at 135 and 170 mV are not
compared (different potentials) and are listed only.

## 7. Seal

1. **Freeze:** import the bank, hash sources and spectra, commit this
   protocol, the importer, the analysis script and the bank.
2. **Open** once: `python3 scripts/test9/ferri.py --binary <eis> --work
   <scratch> --out paper/evidence/test-9/result.json`, report.

## 8. Reporting commitments

Unless withdrawn under §1, the result is reported whether the test passes or
fails, with every endpoint, labelled as a prospective test. After the freeze
no endpoint, population, gate or analysis is changed.
