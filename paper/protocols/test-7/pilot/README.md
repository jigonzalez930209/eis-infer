# Test 7 — pilot screening (2026-11-18, declared before the freeze)

**Not the sealed sample.** The released engine (binary SHA-256 `79d228d6…10ec5`,
no flag) was run on these nine sweeps before the protocol was frozen, to check
the instrument, the export format and the networks. None of these files, and no
re-export of the same sweeps, enters the sealed sample; the sealed sample is
measured afterwards (full range, three replicates per network, measured
components, chain measurements).

**Source.** `evidence/20261118 - copia/` (commit 32f2897), TEQ4Z potentiostat,
no Faraday cage. The exports hold 50 points from 19 999.9 Hz to 0.1 Hz
(≈ 9.2 points per decade), although 100 kHz–0.1 Hz at 10 points per decade was
set. `evidence/20261118/` holds the same sweeps, minus `p(10k,100nF)` and the
14:38 N4 repeat; its 13:44 N4 sweep is byte-identical to the copy's
`100-p(1k,100nF)-p(100k,1uF)`. Components were not measured; the values are
those of the file names.

**Run.** 11 seeds (42, 1–10), full mode, 1 024 starts, report artefacts, no
split; seed 42 primary; class match as in test 6
(`physical_set.matches(…, True, lossy=True)`). `score.json` per spectrum,
`seeds.csv` Top-1 of every seed, `bank/` the imported spectra.

**Findings (seed 42).**

| file | network | Top-1 | class | seeds in class | state |
| --- | --- | --- | --- | --- | --- |
| `1k-1uF serie` | N1 | `R0-p(R1,CPE1)-p(R2,CPE2)-W1` | no (`R0-C1` 4th in Top-5) | 0/11 | not identifiable |
| `p(10k,100nF)` | N2 | `R0-p(R1,C1)` | yes | 11/11 | not identifiable |
| `p(100,100nF)` | N2 | `R0-p(R1,C1)` | yes | 11/11 | not identifiable |
| `100-p(1k,1uF)` | N3 | `R0-p(R1,CPE1)` | yes | 11/11 | not identifiable |
| `100-p(1k,100nF)` | N3 | `R0-p(R1,CPE1)` | yes | 11/11 | not identifiable |
| `100-p(1k,100nF)-p(10k,1uF)` | N4 | `R0-p(R1,CPE1)-p(R2,C2)` | yes | 11/11 | predictively equivalent |
| `100-p(1k,100nF)-p(100k,1uF)` | N4 | `R0-p(R1,C1)-p(R2,C2)` | yes | 11/11 | predictively equivalent |
| `p(10nF, 1k -p(1uF, 10k))` | N5 | `R0-p(R1,C1)-p(R2,C2)` | yes (response-equivalent) | 11/11 | not identifiable |
| `1k` | Rprec | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | — | — | not identifiable |

Gated N1–N5: Top-1 class 7/8, constructed class in Top-5 8/8, no `Resolved`,
no noise-free flag, Lin-KK pass on all nine.

**Labels.** Two file names disagree with the fitted values: `p(100,100nF)` fits
R1 ≈ 9.87 kΩ (as `p(10k,100nF)`), and `…-p(100k,1uF)` fits R2 ≈ 9.92 kΩ. For the
sealed sample every component is measured before assembly and labelled.

**Consequences for the sealed measurement.** The R–C series network (N1) is
the weak case: the engine adds a Warburg and an inductive CPE at low
frequency, where |Z| is largest. The 1 kΩ resistor is over-fitted (a lead
inductance of ≈ 7 µH plus two non-physical CPEs). Neither observation changes
the protocol, the engine or a gate.
