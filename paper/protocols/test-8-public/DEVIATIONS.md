# Test 8P — deviations from the registered protocol

Registered protocol: `PROTOCOL.md` at commit `0f4bfbf` (2026-11-28).

## Deviation 1 — source P2 excluded (2026-11-28, before any engine run)

**Description.** The P2 archive (`Impedance measurements.zip`, MD5 verified)
documents a logarithmic sweep of 801 points from 40 Hz to 110 MHz
(`config.txt`: `SWEEP TYPE: LOG`). The frequency vector of every
impedance-analyser file is linear instead: 40 Hz, then steps of 137.5 kHz.
Under the registered 1 MHz cut (§4) each spectrum keeps 8 points (40 Hz and
seven points between 137.5 kHz and 962.5 kHz); above 1 MHz the response of the
components is dominated by self-resonance, outside the documented topology.
P2 therefore cannot be analysed under the protocol. Every P2 network file is
read and listed in `datasets/banks/test8-public/excluded.csv` with its group
and topology (5 of group A, 81 of group B); none is run.

The decision was made from the frequency vector alone, before any engine run
on any spectrum of the test.

**Effect.**

* Group B (networks with inductors) has no spectrum: Q4 is **not
  evaluable**, and group B is reported as not covered, like group C.
* Because two of the five gated questions cannot be answered by the
  registered design (Q4 here, and group C by §4), the test cannot pass as
  registered. Q1, Q2, Q3 and Q5 are reported with their gates; the outcome
  is reported as "Q1–Q3 and Q5 passed/failed; B and C not covered", never as
  a pass of test 8P.
* The gated population G is P1 (388 spectra of the Gamry UDC4 dummy cell)
  and the two P3 networks. P1 is one circuit measured in many
  configurations; results are also reported per source.
