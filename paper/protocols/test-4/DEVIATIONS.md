# Sealed test 4 — deviations

Departures from `PROTOCOL.md`, recorded as they are found (date, description,
effect on the endpoints).

## 2026-11-05 — sealed synthetic seed (before the freeze)

The generator cannot place three separated arcs in a band of about two
usable decades for some seeds, and then exits with an error (the known edge
case of `scripts/test3/synthetic.py`, `paper/protocols/test-3/DEVELOPMENT.md`).
The generator is not changed, so the test-3 draw stays byte-exact.

The sealed seed was therefore drawn at random (Python `secrets`) until the
generator completed. The first try and two more random seeds failed; the
fourth seed succeeded. The only thing observed was whether the generator
exited without an error. The probe output was deleted unread, and the frozen
draw was generated again by `freeze.py`.

Effect on the endpoints: none.
