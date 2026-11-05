# Engine revision for sealed test 3 — development log

Everything here comes from **development data**, as `PROTOCOL.md` §4
defines it:
* the synthetic validation draw (seed 118294061, and seed 772201944 for a
  second draw);
* the 100 spectra of the critical 100 × 20 sample, split into dev-A and dev-B
  (`development/devA.txt`, `devB.txt`; `devA20.txt` is the first 20 of dev-A);
* already-opened spectra.

No engine has been run on any spectrum of sealed test 3. The numbers are in
`development/results.json`.

The development baseline is a local build of the paper engine (commit
`10bb29f`; same sources as `64f47e0` plus experiment-only CLI flags with
unchanged defaults). Its binary hash differs from the frozen
`24fb7709…`, which exists only on the evaluation machine and is the
baseline of the test itself.

## Results so far

### Synthetic validation draw (seed 118294061)

The endpoint code is the one the test uses (`scripts/test3/endpoints.py`).

| endpoint | baseline | c5 (current HEAD) | gate |
| --- | --- | --- | --- |
| E1 Top-1 truth, in-library KK-consistent (200) | 146 | 161 (+7.5 pp, 95 % CI +3.2 to +11.9) | pass |
| E3 precision of `Resolved` | 0 `Resolved` | 33/34, Wilson lower bound 0.85 | pass |
| E4 out-of-library `Resolved` (78) | 1 | 1 | pass |
| E5 drift → `DataInvalid` (52) | 0 | 0 | **fail** |
| E8 noise-free recognised / false flags | 0 / 0 | 52/52 / 0 of 278 | pass |

How the candidate got there:
* **c3** (noise-free detection and ranking floor): E1 148, E8 passes.
* **c4** (adds the support-set cascade): E3 reaches 35 `Resolved`, but with
  a Wilson lower bound of 0.74, so the gate fails.
* **c5** (adds the classical Randles circuits, the exact-reproduction rule on
  noise-free spectra and the Kramers–Kronig band) passes E3.

The validation draw comes from the same generator as the sealed draw.

### Second synthetic validation draw (seed 772201944)

Run once with c5, unchanged, as a check against rules tuned to one draw. The
first draw, re-run on the evaluation machine, reproduced the numbers above
exactly (the engine is deterministic across machines).

| endpoint | baseline | c5 | gate |
| --- | --- | --- | --- |
| E1 Top-1 truth (200) | 143 | 159 (+8.0 pp, 95 % CI +3.7 to +12.5) | pass |
| E3 precision of `Resolved` | — | 31/33, Wilson lower bound 0.804 | pass |
| E4 out-of-library `Resolved` (78) | — | 2 | pass |
| E5 drift → `DataInvalid` (52) | 0 | 0 | **fail** |
| E8 noise-free recognised / false flags | — | 51/52 / 0 of 278 | pass |

E1, E3, E4 and E8 hold on both draws. E3 has almost no margin. The pooled
precision (64/67) gives about a 20 % chance that a third draw of the same size
fails the Wilson gate. Both wrong `Resolved` runs have a truth ending in `Wo1`
and select the same circuit with a series `C1`, on 29–34 points:

* in `s3-val-0128` (correlated noise) the truth trails by 13.7 AICc;
* in `s3-val-0218` the truth fits at ΔAICc 3.1 but is discarded as not
  converged.

A rule that counts non-converged fits inside the support window as
competitors was evaluated offline and rejected. It blocks 26 of the 33
`Resolved` runs, almost all of them correct: a stalled supermodel at a
boundary, such as `R0-p(R1,C1)` over a true `R0-C1`, is everywhere. In that
band `Wo` is the one-edit supermodel of `C`, and only the generator's prior
separates them. No engine change was made.

### Seed stability (dev-A, 11 seeds, full mode)

On dev-A20, the canonical Top-1 is identical in every seed for:

| variant | stable | McNemar vs baseline | CPU |
| --- | ---: | --- | --- |
| baseline, c5, `--refine-starts 64` | 15/20 | — | 1× |
| `--multistarts 4096` | 16/20 | b = 2, c = 1, p = 0.5 | ~3.7× |
| `--neighbour-rounds 4 --neighbour-starts 1024` | 16/20 | b = 1, c = 0, p = 0.5 | ~1.2× |

On all of dev-A the baseline and c5 are both stable for 33 of 50. On
dev-B, run once at the end, both are stable for the same 25 of 50 spectra
(0 gained, 0 lost). Target 1 (E2) is **not met**: c5 goes to the test with
the baseline's seed stability. Since E5 also fails on both validation draws,
the author decided (2026-11-05) to stop the revision and open the test with
c5. The result will be reported whichever way the gates go.

What the diagnosis shows:
* Most remaining instability is a better circuit two edits away from the modal
  one (14 to 66 AICc units better) that only some seeds discover. These are
  not ties.
* With 4 096 starts, the "neighbour not generated" cause disappears and what
  is left is mostly that discovery.
* Earlier counts of "instability" included aliases (`L0-R0-…` versus
  `R0-L0-…`). The harness now uses `reports.canonical`, the E2 function.

## Decisions taken with the author

* **Protocol:** develop on declared development data and judge on a new sealed
  test. Test 3 was frozen and pushed before the first engine change
  (`10bb29f`, 2026-11-05 15:54:25 UTC).
* **Composition:** synthetic labelled, new measured banks, and unseen spectra
  of used banks. EIS-GPT was dropped because the record has no per-spectrum
  circuit.
* **Gates:** proposed by Claude and accepted.
* **E5 stays as pre-registered** (author's decision, 2026-11-05). It is
  probably unreachable with any Kramers–Kronig test: linear drift of 3–10 %
  is absorbed by Lin-KK and its residual signature matches correlated noise.
  If E5 fails, the candidate is not adopted, and the result is published as a
  negative.

## Hypotheses tested and rejected

* **Admitting neighbour reductions at AICc parity.** dev-A 29/50 against
  32/50 (earlier harness canonical). Reverted.
* **"The screening exhausts the evaluation budget."** False. Production uses
  100 000 evaluations (`candidates.rs::baseline_fit_config`); the maximum
  observed was 68 949. The 256-start multistart blocks belong to neighbour
  fits. The 1 024 library starts are screened in full.
* **More refined starts (`--refine-starts 64`).** No change.
* **Every move around the runners-up (S1, 2026-11-05).**
  * Diagnosis on dev-A, where c5 reproduces 33/50 on the evaluation machine.
    A runner-up of the top 3 explores only its reductions. A diffusion model
    ranked 4th or lower gets every move.
  * Example: in `…0018_SOC45eis`, `struct_3cpeg` ranks 2nd in 10 seeds and
    never tries `+L`. It ranks 6th in one seed and finds `[+L]`, 52 AICc
    better.
  * On dev-A20 (11 seeds) the change gave 13/20 against 15/20 (0 gained,
    2 lost). More moves create more near-tied variants that depend on the
    seed. Reverted.
* **Remaining instability by pattern (dev-A, c5).** 17 unstable spectra:
  * discovery: a much better circuit (ΔAICc 22–311) that one or two seeds
    reach;
  * optimisation: the same circuit at ΔAICc 0 in one seed and 33–70 worse in
    the rest;
  * genuine ties: CPE → C at ΔAICc 2.2–2.5.

  Behind the first two, the parent's library fit varies by up to 60 AICc
  across seeds. That variation decides which models are explored.

## Findings that the paper must reflect

* **The Randles claim.** The baseline library has no classical Randles circuit
  (`R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-G1)`); it calls the series forms
  `R0-p(R1,CPE1)-W1/G1` "Randles". Manuscript §2.2 is inaccurate (see
  `DEVIATIONS.md`).
* **`Resolved` was unreachable.** In the baseline, split runs never reach
  `Resolved`, because the old cascade judged competition on the whole Top-5.
* **Lin-KK leniency.** `approximation_limited` downgrades `fail` to
  `conditional_pass` even at a 24 % residual with runs z = −5. Not changed;
  changing it moves `DataInvalid` on measured banks and needs its own
  evaluation.
* **Generator edge case.** `synthetic.py` cannot place three separated arcs in
  a band of about 2 usable decades (seed 772201943). Not fixed, because any
  change of its RNG consumption would break the byte-exact regeneration of the
  sealed draw.

## Engine changes on HEAD (all with unit tests; 488 tests, clippy clean)

| commit | change |
| --- | --- |
| `da99f29` | Lin-KK `noise_free` flag; ranking floor `rss + 2n·(1e-5)²` on noise-free spectra |
| `00159d2` | Support-set cascade (ΔAICc ≤ 8), support envelope, exact-reproduction limit (1e-8) on noise-free spectra |
| `d6e7487` | Kramers–Kronig-consistent band (one edge, ≥ 2/3 of points, ≥ 2 decades, band residual ≤ 0.05); classical Randles W/G in the protected tier; `--max-evaluations` |
| `7db3061` | Development harness, shared endpoint code, synthetic `--seed` |
