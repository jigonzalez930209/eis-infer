# Pending tasks

Items that the manuscript cannot close with the data available in this
repository. Each one names what blocks it and how it will be checked, so that
a later session can pick it up without re-deriving the context. The manuscript
marks every open item with `xxxx`; `grep -n xxxx paper/MANUSCRIPT.md` finds them.

Status key: **open** (needs work), **blocked** (needs data or a decision that is
not in the repository), **done** (kept for the record).

## Manuscript values

| # | item | where | status | what it needs | how it is checked |
| --- | --- | --- | --- | --- | --- |
| 1 | Identity, Nyquist/Bode and parameter states of the case-study spectrum (Figure 2) | Results 3.2 | done | `scripts/paper/case_study.py`; `paper/evidence/case_study/case.json`; Figure 2 built (galeotti-lipo LiPO_1-c045-s019) | `scripts/paper/case_study.py` (to write); the figure is built by `make figures` |
| 2 | AICc re-scoring of the harmonised set: 115/147 is a post-hoc reanalysis | Results 3.4 | done | `scripts/evaluation/harmonized_aicc.py` reproduces 115/147 and 34/147 with the final engine (`paper/evidence/harmonized_150/aicc_rescore.json`) | the script's output must reproduce 115/147 and 34/147 |
| 3 | Share of the 115/147 → 126/147 gap due to candidates outside the seven shared circuits, and to the parsimony window | Results 3.4 | done | full-pool AICc 100/147 (outside candidates −15), parsimony window +26 → 126/147 | a table with the two contributions summing to the gap |
| 4 | Count of spectra that pass every earlier gate and reach `StableSelection` in the 20-seed critical sample | Results 3.7 | done | 7/100 reach the last check (88 PNI, 5 TD); `scripts/evaluation/aggregate_decisions.py`, `paper/evidence/stability_100x20_full/decision_states.json` | count from the stored decisions, or re-run the decision with `from_aggregate` |
| 5 | Source of the RMSE limit (8.9 × 10⁻³) in Figure 7B | Figure 7 | done | 1.5 × design median 5.93e-3 in the archived `v3_1_confirmation.py` GATES; `paper/evidence/confirmation-set-b/gates.json` | a file under `paper/manifests/` with the value and its date |
| 6 | Meaning of "rank" in Figure 6B (assumed: position in the AICc order) | Results 3.5 | open | the code of `top5_uncertainty_150` | a line in `paper/evidence/top5_uncertainty_150/README` or a code reference |
| 7 | Status of the v0.3 campaigns (fraction of queues complete) | Methods 2.14, Limitations | done | all queues complete (`scripts/campaigns_v03/CAMPAIGN_PLAN.md`) | the status line in Methods 2.14, updated from the queue logs |
| 8 | v0.3 results (Table of the separate version) | Methods 2.14 | done | Results 3.11 and Table S19; registry `R-V03-*` (`scripts/paper/v03_registry.py`) | a separate results section; never pooled with v0.2 |

## Decisions

| # | decision | status | owner |
| --- | --- | --- | --- |
| D1 | The harmonised track keeps the minimum-RMSE rule as its registered endpoint (34/147). The AICc result is post hoc. | decided (editorial) | author |
| D2 | Envelope presence rates come from `paper/evidence/split_envelope_design/results.csv` (1 763 of 1 800 valid). | decided (editorial) | author |
| D3 | The 90 % coverage line was removed from Figure 7 because it has no source in the repository. | decided (editorial) | author |

## Reproducibility

| # | item | status | what it needs |
| --- | --- | --- | --- |
| R1 | The paper pipeline (figures, tables, PDF, registry, references, checksums) reads only from inside the repository. Checked by `scripts/paper/selfcontained.py`. | done | — |
| R2 | Python environments live in `.venv/` (gitignored), built by `scripts/setup_envs.sh` with `uv`. `.venv/paper` rebuilds the paper; verified. | done | the script has to finish on a clean machine and `.venv/paper` has to rebuild the figures |
| R3 | The AutoEIS environment is `.venv/autoeis` (it was `~/.cache/eis-autoeis-venv`). `setup_autoeis.py --check` reports EquivalentCircuits 0.3.1 and Optim 1.7.0; verified. | done | same as R2 |
| R4 | The v0.2 archive (`~/Downloads/eis-infer-rs-v0.2`, 9.4 GB: `benchmarks/` 3.2 GB and `data/` 6.2 GB) is not in the repository. The campaign harness (`scripts/campaigns_v03/setup_mirror.py`) reads it. | blocked | the archive is large and mostly regenerable outputs. The inputs that the paper uses are already in `datasets/` (25 MB). The raw data should come from `scripts/fetch_datasets.py` with the checksums in `datasets/CHECKSUMS.txt`. |
| R5 | Campaign outputs are not committed (`mirror`, `results/`, `runs/`). Only the summaries in `paper/evidence/` are. | done | — |
| R6 | `CHECKSUMS.json` and `EIS-INFER-complete.pdf` are out of date. | done | run `make paper`, then `python3 scripts/paper/checksums.py --write`, then rebuild the combined PDF |

## Notes for the next session

- Running `scripts/setup_envs.sh` takes several minutes (Julia for AutoEIS).
- Figures are regenerated with `make figures` using `.venv/paper`. The matplotlib
  version changes the bytes of every PNG and SVG, so commit the figures in one batch.
