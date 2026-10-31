"""Bank for the mixed impedance record (Zenodo `10794584`).

Source: `data/real/impedance-mixed/` — "Impedance data for various
electrochemical and electrical systems", four files with the same data
model (`f`, `omega`, `z`, `z_real`, `z_imag`, `z_modulus`, `z_phase`):

- `li_ion_panasonic.json` — commercial Li-ion cell (10 kHz-0.01 Hz);
- `li_ion_a123.mat`       — A123 LiFePO4 cell;
- `rfb.mat` / `rfb.json`  — redox-flow battery (the two files carry the
  *same* data: the adapter keeps the `.mat` and records the duplicate).

Runs under a scipy-capable interpreter (two of the four sources are
`.mat`):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters impedance-mixed
"""

from __future__ import annotations

import json
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "impedance-mixed"
SOURCE = (
    "Zenodo 10.5281/zenodo.10794584 (impedance of Li-ion, LiFePO4 and "
    "redox-flow systems in one record)"
)
LABELS = {
    "li_ion_panasonic": "Li-ion Panasonic",
    "li_ion_a123": "LiFePO4 A123",
    "rfb": "Redox flow battery",
}


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import numpy as np
    import scipy.io as sio

    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per system: 10 kHz-0.01 Hz; z_imag is the "
            "signed imaginary part as stored. rfb.mat and rfb.json are "
            "bit-identical in content (verified): the .mat is kept and "
            "the duplicate is recorded here."
        ),
    )
    data = {}
    json_path = root / "li_ion_panasonic.json"
    payload = json.loads(json_path.read_text())
    data["li_ion_panasonic"] = (payload["f"], payload["z_real"], payload["z_imag"])
    for name in ("li_ion_a123", "rfb"):
        payload = sio.loadmat(root / f"{name}.mat")
        data[name] = (
            np.ravel(payload["f"]).tolist(),
            np.ravel(payload["z_real"]).tolist(),
            np.ravel(payload["z_imag"]).tolist(),
        )
    for key, (frequencies, z_real, z_imag) in data.items():
        writer.add(
            key,
            LABELS.get(key, key),
            [float(value) for value in frequencies],
            [complex(float(re), float(im)) for re, im in zip(z_real, z_imag)],
        )
    return writer.write()
