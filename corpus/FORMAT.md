# Data format

Every bank directory contains the exact normalized data consumed by the engine.
The raw source archives are not included; the source reference and the
transformation are recorded in `manifest.json` and `PROVENANCE.md`.

## `spectra.csv`

Long/tidy CSV with one row per measured point:

| column | meaning |
| --- | --- |
| `id` | spectrum id, unique **within the bank**; use `bank/id` as the global key |
| `label` | bank-specific condition/class label (not necessarily a circuit) |
| `frequency_hz` | frequency in Hz |
| `z_re` | real part of the impedance in ohm |
| `z_im` | imaginary part of the impedance in ohm (negative for capacitive response) |

Rows for one `id` are contiguous and ordered by frequency. No smoothing,
interpolation or filtering is applied unless the bank manifest says otherwise.

## `truth.csv`

| column | meaning |
| --- | --- |
| `id` | spectrum id |
| `label` | bank label |
| `expression` | published equivalent-circuit expression in the engine DSL; empty when the source publishes none |
| `points` | number of points in the spectrum |
| `source` | bank slug |

Synthetic banks can add ground-truth columns (`parameters`, `noise`, `seed`).

## `params.csv` / `labels.csv`

Optional companions. `params.csv` carries the source/ground-truth parameters;
`labels.csv` carries source metadata that is not a circuit label.

## `manifest.json`

Bank-level provenance: source string, DOI/URL, adapter, transformation notes,
counts, label mapping, source hashes, file hashes and validation counts.

## Quick start

```python
import pandas as pd
df = pd.read_csv("banks/batteries/batterydev500/spectra.csv")
spectrum = df[df["id"] == "L-R-RCPE-000"].sort_values("frequency_hz")
```

Split a bank into per-spectrum CSVs accepted by the engine:

```bash
python tools/split_spectra.py banks/batteries/batterydev500 --out spectra
eis analyze --input spectra/L-R-RCPE-000.csv --output report --mode full
```

Validate the extracted corpus against its checksums and manifest:

```bash
python tools/validate_corpus.py
```
