"""Bank for the EIS-GPT training corpus (`data/real/eis-gpt/`).

Source: Zenodo `10.5281/zenodo.19994257` (EIS-GPT, Jingwen730/EIS-GPT).
`train_eis.pt` is a torch-saved tensor `(81000, 50, 3)`:

- channel 0: frequency (Hz), a shared descending log grid 1 Hz - 100 kHz
  (50 points; matches the paper's "1 Hz-100 kHz" statement and the
  generator's `param_range.csv` sampling);
- channel 1: Z' (ohm);
- channel 2: -Z'' (ohm, non-negative: the generator's plotted quantity).

The bank stores `frequency_hz = channel 0`, `z_re = channel 1` and
`z_im = -channel 2` (our sign convention: capacitive arcs are negative).
The tensor carries no spectrum-to-circuit pairing, so every `expression`
stays empty; `all_unique.pt` (963 tokenised DAGs: `node_types`,
`node_vids`, `attention_mask`) is written as `circuits.json` companion.

The `.pt` files are read **without torch**: they are zip archives with a
pickle of `_rebuild_tensor_v2` metadata plus raw float storages; a
minimal unpickler resolves the storages and the tensor views. This
reader is the only dependency (stdlib + numpy).
"""

from __future__ import annotations

import collections
import io
import json
import pickle
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "eis-gpt"
SOURCE = (
    "Zenodo 10.5281/zenodo.19994257 (EIS-GPT training corpus: "
    "81 000 synthetic spectra, 50 points each, 1 Hz-100 kHz)"
)
DTYPES = {
    "FloatStorage": "float32", "DoubleStorage": "float64",
    "LongStorage": "int64", "IntStorage": "int32",
    "ByteStorage": "uint8", "BoolStorage": "bool",
}


def _rebuild_tensor(storage, offset, size, stride, requires_grad=False, hooks=None):
    """Stand-in for `torch._utils._rebuild_tensor_v2` (metadata only)."""
    return storage, offset, tuple(size), tuple(stride)


class _Unpickler(pickle.Unpickler):
    """Unpickles the torch metadata without importing torch."""

    def find_class(self, module, name):  # noqa: D102 - pickle hook
        if module == "torch._utils" and name == "_rebuild_tensor_v2":
            return _rebuild_tensor
        if module == "torch":
            return name  # storage class name, resolved to a dtype later
        if module == "collections" and name == "OrderedDict":
            return collections.OrderedDict
        raise pickle.UnpicklingError(f"unexpected pickle class {module}.{name}")

    def persistent_load(self, pid):  # noqa: D102 - pickle hook
        _, cls, key, _device, numel = pid
        return (cls, key, numel)


def load_pt(path: Path) -> dict | "object":
    """Loads a torch `.pt` tensor (or dict of tensors) without torch."""
    import numpy as np

    archive = zipfile.ZipFile(path)
    prefix = archive.namelist()[0].split("/")[0]
    meta = _Unpickler(io.BytesIO(archive.read(f"{prefix}/data.pkl"))).load()

    def materialise(entry):
        (cls, key, _numel), offset, size, stride = entry
        dtype = np.dtype(DTYPES[cls])
        raw = np.frombuffer(archive.read(f"{prefix}/data/{key}"), dtype=dtype)
        strides = tuple(step * raw.itemsize for step in stride)
        view = np.lib.stride_tricks.as_strided(raw[offset:], shape=size, strides=strides)
        return np.ascontiguousarray(view)

    if isinstance(meta, dict):
        return {key: materialise(value) for key, value in meta.items()}
    return materialise(meta)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import numpy as np

    root = DATA / SLUG
    tensor = load_pt(root / "train_eis.pt")
    frequencies = [float(value) for value in tensor[0, :, 0]]
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Synthetic corpus: one spectrum per tensor row; frequency = "
            "channel 0 (Hz, grid shared by every row, descending 1e5->1), "
            "z_re = channel 1, z_im = -channel 2 (the tensor stores -Z''). "
            "No spectrum-circuit pairing is stored, so expressions are "
            "empty; the 963 unique tokenised circuits of all_unique.pt are "
            "written next to the bank as circuits.json."
        ),
    )
    for index in range(tensor.shape[0]):
        impedance = [
            complex(float(z_re), -float(z_im))
            for z_re, z_im in zip(tensor[index, :, 1], tensor[index, :, 2])
        ]
        writer.add(f"spectrum-{index:05d}", "train", frequencies, impedance)
    directory = writer.write()

    circuits = load_pt(root / "all_unique.pt")
    companion = {
        "source": "eis-gpt all_unique.pt (tokenised circuit DAGs)",
        "count": int(circuits["node_types"].shape[0]),
        "node_types": np.asarray(circuits["node_types"]).tolist(),
        "node_vids": np.asarray(circuits["node_vids"]).tolist(),
        "attention_mask": np.asarray(circuits["attention_mask"]).tolist(),
    }
    (directory / "circuits.json").write_text(json.dumps(companion))
    return directory
