# Evaluation layer

This directory is the Python evaluation layer of the paper. It reads the
per-spectrum reports written by the frozen Rust engine and recomputes the
paper numbers; it never changes a stored decision. The scripts are included for
audit and for a full local reproduction.

## Public release layout

The public release ships:

- the exact input spectra under `datasets/`;
- the labels and source manifests under `datasets/`;
- the aggregate evidence under `paper/evidence/`;
- the paper tables and figures under `paper/tables/final/` and
  `paper/figures/final/`.

The per-spectrum campaign trees (one report directory per seed and spectrum)
are not committed; they are large and are regenerated from `datasets/`.

## Quick reproduction

```bash
cargo build --release -p eis-pipeline --bin eis
python3 scripts/reproduce/run_campaign.py \
  --campaign datasets/campaigns/stability_100x20 --limit 2 --mode quick --starts 32
```

For the capsule:

```bash
make smoke
```

## Full evaluation tree

The full scripts expect a `paper-evaluation/` tree with the stored reports and
normalised tables. To rebuild that tree locally:

```bash
python3 scripts/reproduce/run_campaign.py --campaign datasets/banks/batterydev500 --mode full
python3 scripts/reproduce/run_campaign.py --campaign datasets/campaigns/sealed_final_test --mode full
# then point the evaluation scripts at the generated runs
```

The original working archive used `paper-evaluation/` as the parent. The
public release deliberately keeps the engine, the exact inputs and the
aggregate evidence small enough for GitHub; the full per-spectrum tree is a
local artefact.

## Scripts

| script | purpose |
| --- | --- |
| `run.py` | normalise stored reports and outcomes |
| `tables.py` | build the paper tables from normalised outcomes |
| `sensitivity.py` | recompute certified-reference sensitivity |
| `audit.py` | claim and denominator audit |
| `audit_consistency.py` | Group 2 consistency invariants |
| `capsule.py` | legacy capsule entry point (the public capsule is `scripts/paper/capsule.py`) |
| `figures.py` | historical figure builder |
| `reports.py` | stored-report reader and canonicaliser |
| `top5_analysis.py` | Top-5 aggregate/stability/envelope analysis |
| `identifiability.py` | parameter-state analysis |
| `stability_quadrants.py` | topology/parameter quadrants |
| `drt_*.py` | DRT solver and selector audits |
| `autoeis_*.py`, `harmonized.py` | external-tool tracks |

The exact commands used by the working archive are in
`docs/REPRODUCIBILITY.md` and `paper/SUPPLEMENT.md` S14.
