# Test 8 — laboratory plan

Lab work for weaknesses 1, 2, 8, 9 and 11 of
`paper/audits/WEAKNESSES.md`. The items under "before the
deposit" do not touch the test-8 sample and can be done now.

## Before the deposit (independent of test 8)

1. **Discarded standards of test 7 (weakness 8).** Measure the 11.4 Ω and
   100.6 Ω resistors used in test 7 with the LCR meter at 100 Hz, 1 kHz and
   10 kHz, and with a four-wire DMM in DC. Record in
   `paper/evidence/calibration/standards-lcr.csv` (`standard, nominal_ohm,
   dc_ohm, lcr_100hz, lcr_1khz, lcr_10khz, meter, date`). If the measured
   values explain the 11.8 % and 2.85 % errors of Table S10, the exclusion is
   justified by data; if not, the exclusion is reported as a limitation.
2. **Components of test 7 (weakness 9).** Re-measure every component of
   N1–N9 with the LCR meter and add the values to `components.csv` of test 7
   as a new column, without changing the recorded values.
3. **Metadata of test 7.** Fill in what can still be recovered: cable
   lengths, cage, firmware, room temperature. The amplitude is recovered:
   50 mV rms, read from the technique parameters of every TEQ4Z export.

## Test 8 sessions

* Two sessions on different days; standards at the start and at the end of
  each (protocol §4).
* Order of networks randomised within each session (`random.Random(8)` over
  the network list, recorded before the session).
* If a second potentiostat is available, session 2 is repeated on it as a
  secondary analysis (not gated).
* Ferro/ferricyanide: Au disk polished to 0.05 µm alumina, cleaned by CV in
  0.5 M H2SO4; fresh solution, N2 purged; DC at the open-circuit potential
  measured 5 min before the sweep; 10 mV rms.

## Deposit

OSF project with the protocol, this plan, `scripts/paper/accuracy_window.py`
(rule) and `scripts/fastsuite/physical_set.py` (scoring) at the commit of the
deposit. The DOI goes into `paper/manifests/test-8-manifest.json` and into
Section S7 of the supplement.
