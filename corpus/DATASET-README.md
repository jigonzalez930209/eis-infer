# EIS corpus — normalized engine-ready spectra (v1)

**142,691 spectra · 48 banks · 7 sectors · 7,580,436 points.**

This is the **normalized dataset used directly by the engine**, not a copy
of the raw source archives. Each bank contains a tidy `spectra.csv` with
`id,label,frequency_hz,z_re,z_im`, a `truth.csv` with the published circuit
expression where one exists, optional `params.csv`/`labels.csv` and a
`manifest.json` with the source DOI/URL, adapter and transformation notes.

## Structure

```
banks/<sector>/<bank>/spectra.csv
banks/<sector>/<bank>/truth.csv
banks/<sector>/<bank>/params.csv        # when available
banks/<sector>/<bank>/labels.csv        # when available
banks/<sector>/<bank>/manifest.json
tools/split_spectra.py
tools/validate_corpus.py
FORMAT.md   PROVENANCE.md   LICENSE-NOTES.md   manifest.json
CHECKSUMS.txt
```

## Quick start

```python
import pandas as pd
df = pd.read_csv('banks/batteries/batterydev500/spectra.csv')
```

To run the engine on one spectrum, split the bank first:

```bash
python tools/split_spectra.py banks/batteries/batterydev500 --out spectra
eis analyze --input spectra/L-R-RCPE-000.csv --output report --mode full
```

## Verify

```bash
sha256sum -c CHECKSUMS.txt
python tools/validate_corpus.py
```

`FORMAT.md` defines every column and unit; `PROVENANCE.md` maps each bank
to its source and adapter; `LICENSE-NOTES.md` records the licence boundary.
Cite the Zenodo record shown on the record page.
