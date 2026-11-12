# Sealed test 6 — laboratory dummy cells of known construction

**Status:** frozen before any engine run on the spectra below. Its SHA-256 is
recorded in `paper/manifests/test-6-manifest.json`; a change of this file
after the freeze invalidates the test.

## 1. Purpose

Test 5 ran the engine on public measurements of dummy cells and failed its
topology gates: on measurements far more precise than accurate, the default
ranking preferred a larger circuit describing the measured assembly to the
built network. The engine of the paper now selects at instrument accuracy by
default (`pipeline::accuracy`, relative accuracy 0.003 of |Z|). That mode was
specified with the test-5 spectra in view, so test 5 cannot validate it. Test 6
is its prospective test: networks built from discrete components in the
authors' laboratory, measured on 5 May 2026, never run through any engine
before the opening.

## 2. Engine

The released engine of the paper, with the instrument-accuracy mode on by
default. Its repository commit and binary SHA-256 are written into the
manifest at the bind step (§7). No other engine is run; the preceding release
(c7r, binary `79d228d6…`) is run as the comparator with the same arguments.

## 3. Sample

18 impedance spectra exported by the laboratory potentiostat as `.teq4Z`
files, plus the workbook `all.xlsx`, in `datasets/20260505/`. The SHA-256 of
every source file is recorded in `paper/protocols/test-6/source-sha256.txt`.
Each spectrum is imported, without re-gridding or smoothing, into a bank with
the format of the other banks (`frequency_hz,z_re,z_im`) from the columns
frequency, |Z| and phase (degrees) of the `.teq4Z` data block; rows with zero
frequency are padding and are dropped. `all.xlsx` is not used.

The constructed topology of each spectrum is the one written in its file name
(the importer's table `NETWORKS`). The nominal component values were not
recorded with the measurements, so no endpoint compares a fitted value with a
nominal one: the fitted values of every Top-1 are reported as a description of
each network, not as a validation.

| population | spectra (file name) | constructed topology | in the library |
| --- | --- | --- | --- |
| L1 series RC | `r1-c1`, `r1-c2`, `r1-c3`, `r1-c4` | `R0-C1` | yes |
| L2 parallel RC | `p(r1,c1)`, `p(r1,c2)`, `p(r1,c3)`, `p(r1,c4)` | `p(R1,C1)` | yes |
| L3 two arcs | `r3-p(r5,c4)-p(r2,c3)`, `p(r3.3k,c0.1uF)-p(3.3k,c1uF)-r330` | `R0-p(R1,C1)-p(R2,C2)` | yes |
| L4 resonant | `r1-p(c4,l1)`, `r1-p(c4,l4)` (three sweeps) | `R0-p(C1,L1)` | no |
| L5 resonant + arc | `r1-p(L3,C4)-p(c3,r5)` (three sweeps) | `R0-p(C1,L1)-p(R2,C2)` | no |
| L6 | `r23-22+-10` | not recorded | — (enters Q4 only) |

"In the library" is a property of the engine, not of the data: the candidate
generator places an inductor only in series (wiring) or in an adsorption loop,
never in parallel with a capacitor, so it cannot name the L4 and L5 networks.
Spectra of the same network swept over different bands are distinct
measurements but not independent samples; counts are given per spectrum and
per network.

## 4. Data governance

Before the freeze the files were listed, hashed, and one header and the
column layout were read to write the importer; no impedance value was
analysed, no engine was run and no fit was made. Until the opening no engine
runs on any spectrum of the test.

## 5. Run configuration

As test 5: every spectrum is run with 11 seeds (42 and 1–10), full mode,
1 024 starts, report artefacts, no split; the run with seed 42 is the primary
run. No other flag is set (the instrument-accuracy mode is the default).

## 6. Endpoints and gates

Definitions, from `scripts/fastsuite/physical_set.py` (used for test 5), unchanged:
* **canonical match:** canonical equality with the constructed topology
  (`scripts/evaluation/reports.canonical`, leading series resistance dropped);
* **class match:** the constructed topology as an effective network, that is,
  canonical match after accepting a response-equivalent form, a top-level
  series inductance (leads) and a lossy capacitor (every CPE read as a
  capacitor) — `physical_set.matches(selected, constructed, True, lossy=True)`;
* **`Resolved`, answered, noise-free flag:** as in tests 4 and 5.

Gated population G = L1 ∪ L2 ∪ L3 (10 spectra, in the library). Primary runs.

| id | endpoint | population | gate |
| --- | --- | --- | --- |
| Q1 | Top-1 class match | G | at least 75 % |
| Q2 | constructed class in the raw Top-5 | G | at least 90 % |
| Q3 | false certainty: a `Resolved` run whose Top-1 is not a class match | L1–L5 | none |
| Q4 | noise-free flag on a physical measurement | all spectra | none |

The test **passes** when Q1–Q4 all pass.

Secondary endpoints, no gate: Q1 and Q2 under canonical match; per-population
counts; L4 and L5 Top-1, validity state and false certainty; L6; the fitted
element values of each Top-1; Lin-KK status and residual; whether the accuracy rule applied;
canonical Top-1 stability across 11 seeds; the comparator on every endpoint
(paired, exact McNemar on Q1); run time.

## 7. Seal

1. **Freeze:** this protocol, `source-sha256.txt`, the importer
   (`scripts/test6/import_teq4z.py`) and the analysis code
   (`scripts/test6/lab.py` with the modules it imports) are recorded in the
   manifest by `scripts/test6/lab.py freeze`, committed and pushed. No engine runs before this commit.
2. **Bind:** the imported banks, the engine binary and the comparator binary
   are hashed into the manifest in a separate pushed commit.
3. **Open:** the analysis refuses to run unless every bound hash matches,
   runs both engines once, writes `paper/evidence/test-6/` and records the
   opening in `paper/manifests/test-6-opened.json`.

## 8. Decision and reporting commitments

The outcome is reported whether the test passes or fails, with every primary
and secondary endpoint. After the opening no endpoint, population, gate or
analysis is added, removed or redefined, and the test is opened once.
Deviations are recorded in `paper/protocols/test-6/DEVIATIONS.md` with date,
description and effect.
