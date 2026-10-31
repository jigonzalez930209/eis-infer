# Reproducibility

**Status:** public release  
**Scope:** build, test, regenerate the paper artefacts and run the smoke
capsule.

The repository is the public, pruned release. The full development history and
the raw campaign trees are kept in a private archive; they are not needed to
build the engine, regenerate the published tables and figures, or audit a
number.

## 1. Environment

| item | value |
| --- | --- |
| Rust | toolchain in `rust-toolchain.toml`, edition 2021 |
| Cargo | workspace lockfile `Cargo.lock` |
| Python | 3.10+ for the paper scripts |
| Python packages | `requirements.txt` (`jsonschema` for checks; `matplotlib` for figure regeneration) |
| PDF | `tectonic` for the manuscript and supplement |
| figures | `matplotlib` for regeneration only; the committed masters are final |
| memory guard | `scripts/mem-guard.sh` for heavy commands |

The engine itself has no Python dependency. The Python scripts use the standard
library except for `matplotlib` in the optional figure regeneration.

The source adapters are in `scripts/adapters/`; `scripts/fetch_datasets.py`,
`scripts/fetch-batterydev.sh` and `scripts/fetch-real-data.sh` fetch the public
sources. The exact normalized spectra, labels and source manifests used by the
paper are committed under `datasets/`, so the paper can be audited without
re-downloading the original archives.

## 2. Build and test

```bash
cargo build --release -p eis-pipeline --bin eis
cargo fmt --all -- --check
scripts/check-file-size.sh
scripts/mem-guard.sh cargo clippy --workspace --all-targets -- -D warnings
scripts/mem-guard.sh cargo test --workspace
```

The scientific evaluation profile is:

```bash
scripts/build-eval.sh
```

A public spot check runs the frozen engine on the committed exact inputs:

```bash
python3 scripts/reproduce/run_campaign.py \
  --campaign datasets/campaigns/sealed_final_test --limit 2 --mode quick --starts 32
```

The full evaluation layer is `scripts/evaluation/`; it reads the per-spectrum
reports and regenerates the paper tables. The exact inputs, labels and source
manifests are in `datasets/`.

It builds `target/eval/eis` with locked dependencies and no default features.
The `eis` binary writes twelve artefacts per run (`normalized_spectrum.csv`,
`quality_report.json`, `kk_residuals.csv`, `drt.json`, `ml_predictions.json`,
`candidates.json`, `fits/`, `uncertainty/`, `final_report.json`,
`final_report.md`, `run_config.yaml`, `run_manifest.json`).

## 3. Paper artefacts

The canonical number source is `paper/results_registry.json`. The manuscript
uses `{{R-...}}` tokens; the PDF builder resolves them.

```bash
make tables       # regenerate paper/tables/final/*.md from paper/evidence/
make figures      # regenerate paper/figures/final/*.{svg,pdf,png} (matplotlib)
make paper        # compile paper/MANUSCRIPT.pdf and paper/SUPPLEMENT.pdf
make check        # registry tokens, tables, checksums and paper files
```

The tables and figures scripts never refit and never retype a value: they read
the frozen summaries in `paper/evidence/`. A table or figure that cannot be
regenerated from that evidence is a release failure.

## 4. Registry and checksums

```bash
python3 scripts/paper/registry_tokens.py --check
python3 scripts/paper/tables.py --check
python3 scripts/paper/checksums.py --check
```

`paper/CHECKSUMS.json` records the SHA-256 of the manuscript, supplement,
registry, final numbers, tables, figures and audits. `reproduction/CHECKSUMS.txt`
records the capsule manifest and the published artefacts.

## 5. Smoke capsule

```bash
make smoke
```

The capsule runs the frozen binary on the three small spectra in
`reproduction/data/`, verifies the twelve artefacts plus `report.json`, and
writes `reproduction/manifest.json` with the binary and artefact hashes. It is
a plumbing test, not a scientific reproduction.

## 6. Determinism

- every scientific function is deterministic for the same input, seed and
  configuration;
- per-start RNG streams are pure and context-sensitive;
- one-thread runs are compared after the five documented volatile fields;
- 1/2/4/8 threads are compared in the development archive;
- Rayon parallelism preserves output order or sorts explicitly.

## 7. What is not reproduced

- The raw per-spectrum campaign trees are not in this repository. They are
  large, regenerable from the public banks and kept in the private archive.
- AutoEIS, pyimpspec and impedance.py are external tools with their own
  environments. The final comparison numbers are frozen in
  `paper/evidence/`; rerunning the external tools is not required to verify the
  paper.
- No independent third-party reproduction was performed. This is a declared
  limitation, not a hidden claim.
- No expert panel or multi-institutional validation was performed.

## 8. Failure handling

If a gate fails, record the command, environment and error; do not delete the
failing case; fix and rerun the affected gate. If a frozen confirmation set
was opened, do not rescore it: open a new version with a new set.
