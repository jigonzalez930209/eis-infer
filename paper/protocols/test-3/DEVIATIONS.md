# Sealed test 3 — deviations

Departures from `PROTOCOL.md`, recorded as they are found (date, description,
effect on the endpoints).

## 2026-11-05 — truth match: canonical function (clarification, before any run)

`PROTOCOL.md` §6 says the truth match uses "the engine's canonical signature".
The engine's CLI does not expose that signature for an arbitrary expression
such as a truth circuit. Every earlier truth metric of the paper and the
confirmation sets used `scripts/evaluation/reports.canonical`:
`v3_1_confirmation.run_one` calls it on both the selection and the truth.

Test 3 therefore uses the same function, through
`scripts/test3/endpoints.py::truth_match`. It sorts commutative children,
drops instance indices and strips a leading series resistance.

Effect on the endpoints: none intended; this is the convention of every
earlier truth result. Recorded before any engine run on the sealed sample.

## 2026-11-05 — two "in-library" topologies were not in the baseline library (finding, before any run)

`PROTOCOL.md` §3 lists among the 20 in-library topologies "Randles with W"
and "Randles with G", which the sealed draw spells as the classical Randles
circuits `R0-p(CPE1,R1-W1)` and `R0-p(CPE1,R1-G1)` (diffusion in series with
the charge-transfer resistance, inside the double-layer branch). The
baseline engine's library carries only the series forms
`R0-p(R1,CPE1)-W1` and `R0-p(R1,CPE1)-G1`, which it names "Randles". It
reaches the classical form only when the neighbourhood search happens to
construct it. The paper's statement that the library "always includes the
Randles circuit with a Warburg and with a Gerischer element" is therefore
inaccurate for the baseline. It will be corrected in the manuscript.

Found on the validation draw (seed 118294061) while developing the candidate.
The candidate adds both classical forms to the protected diffusion tier.

Effect on the endpoints: none of the populations or gates change. Two of the
20 in-library topologies (24 of the 240 in-library spectra, 20 of the 200 in
the E1/E3 population) are absent from the baseline's own library. That is
part of what the paired comparison measures and is reported with it.
