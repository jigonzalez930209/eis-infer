# Sealed test 5 — deviations

Departures from `PROTOCOL.md`, recorded before the opening or as soon as they
are found (protocol §9). Each entry gives its date, a description and its
effect on the endpoints.

## 2026-11-09 — import of D3 (before the binding)

The diode log (doi:10.34808/qsv8-v072) holds 346 readings at 26
frequencies, with up to 29 repeated readings per frequency and readings at
5 mHz and 1 MHz, outside the 10 mHz – 100 kHz range that the dataset page
documents. §3 imports spectra "without re-gridding or smoothing". For D3 the
repeated readings at each frequency are averaged as complex numbers, and the
two out-of-range frequencies are left out, giving one spectrum of 22 points.
The impedance is taken from the `|Zx|` and `ph` columns, because the `ReZ`
column of the log has the opposite sign (at 1 kHz, |Zx| = 1 016 Ω at
ph = 350.9° gives 1 003 − j160 Ω, as expected for 1 kΩ in series with 1 µF,
while `ReZ` reads −1 003 Ω).

**Effect:** none on the gates; D3 enters no gate (§3). The D3 endpoints are
read with this transformation.

## 2026-11-09 — licences of D2 and D3 (before the binding)

The two HIADAC datasets of D2 and the D3 dataset are published under CC BY-NC
4.0; the pulse-excitation dataset of D2 under CC BY 4.0. The imported banks
keep the attribution and the licence of every source file in their
`manifest.json`. The HIADAC pages state no component values, so, as §3
provides, those two spectra test the topology only.

**Effect:** none on the endpoints.
