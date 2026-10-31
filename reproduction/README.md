# Reproduction capsule

The capsule lets a reviewer check that the engine builds and produces the
expected report artefacts without the author's machine.

## Smoke test

```bash
cargo build --release -p eis-pipeline --bin eis
make smoke
```

`scripts/paper/capsule.py` runs the engine on the three small spectra in
`reproduction/data/`, verifies the twelve artefacts plus `report.json`, and
writes `reproduction/manifest.json` with the binary and artefact hashes.

Expected result: `smoke_ok=True` and one directory per spectrum under
`reproduction/smoke/`.

## Paper artefacts

```bash
make tables
make figures
make paper
make check
```

The tables and figures are regenerated from `paper/evidence/`; the PDFs are
compiled from `paper/MANUSCRIPT.md` and `paper/SUPPLEMENT.md`. The committed
artefacts are final; regeneration is optional.

## What is not reproduced

The raw per-spectrum campaign trees are not in this repository. They are large,
regenerable from the public banks and kept in the private archive. The external
tool comparisons (AutoEIS, pyimpspec, impedance.py) are frozen in
`paper/evidence/`; rerunning those tools is not required to verify the paper.

No independent third-party reproduction was performed. This is a declared
limitation, not a hidden claim.

## Expected outputs

| path | content |
| --- | --- |
| `reproduction/manifest.json` | binary hash and three-spectrum artefact hashes |
| `reproduction/smoke/<name>/` | twelve artefacts plus `report.json` |
| `paper/tables/final/` | twelve final tables |
| `paper/figures/final/` | eight final figures |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/CHECKSUMS.json` | SHA-256 of every paper artefact |
