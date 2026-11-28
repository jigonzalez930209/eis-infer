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

**Effect.** Group B has no spectrum; it is outside the scope of test 8P (see
deviation 2). The gated population G is P1 (388 spectra of the Gamry UDC4
dummy cell) and the two P3 networks. P1 is one circuit measured in many
configurations; results are also reported per source.

## Deviation 2 — scope of test 8P (2026-11-28, during the run, before any result was read)

**Description.** No public measured data exist for networks with inductors
in the electrochemical frequency range (group B, after deviation 1) or for a
physical constant-phase element with an independent characterisation
(group C). Test 8P is therefore a test of groups A and D only; groups B and C
belong to the laboratory test 8 (`paper/protocols/test-8/`).

**Effect.** Test 8P is evaluated on Q1, Q2, Q3 and Q5 with their registered
gates and **passes when these four pass**. Q4 (group B) does not apply to
test 8P. No gate, population or analysis of groups A and D changes.
