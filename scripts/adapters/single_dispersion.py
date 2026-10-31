"""Bank for the single-dispersion bioimpedance compilation (Zenodo `15795175`).

Source: `data/real/single-dispersion-eis/registros_EIS.mat` — 1457
records of single-dispersion bioimpedance measurements collected from
the literature and the authors' own campaigns, with a MATLAB struct per
record:

    id, device, electrode, sample, freq_range, excitation, v_i, origin,
    eis: (256, 5) double = [frequency_Hz, Z', Z'', |Z|, phase_deg]

(`Data detail.txt` documents the ID ranges: Ayllón 2016 error sets,
DeLorenzo 1997, Bertemes Filho, González Correa, Dell'Osa 2019.) The
numeric code fields are kept in the `labels.csv` companion because the
code legend lives in the source paper; the adapter's label is the ID
range group transcribed from `Data detail.txt`.

Runs under the Autoeis venv (scipy):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters single-dispersion
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "single-dispersion"
# Downloaded source directory in `data/real/` (bank slug and source name differ).
SOURCE_DIR = "single-dispersion-eis"
SOURCE = (
    "Zenodo 10.5281/zenodo.15795175 (single-dispersion bioimpedance "
    "measurements compilation, 1457 records)"
)
GROUPS = [
    (1, 50, "Ayllon2016-free-error"),
    (51, 390, "Ayllon2016-S2-error"),
    (391, 610, "Ayllon2016-S3-error"),
    (611, 660, "Ayllon2016-S4-error"),
    (661, 1060, "Ayllon2016-S5-error"),
    (1061, 1200, "Ayllon2016-S6-error"),
    (1201, 1230, "Ayllon2016-S7-error"),
    (1231, 1232, "DeLorenzo1997"),
    (1233, 1275, "BertemesFilho-experimental"),
    (1276, 1310, "GonzalezCorrea-experimental"),
    (1311, 1457, "DellOsa2019"),
]


def _label(index: int) -> str:
    """Source group of record `index` (1-based) per `Data detail.txt`."""
    for low, high, name in GROUPS:
        if low <= index <= high:
            return name
    return "unknown"


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import scipy.io as sio

    path = DATA / SOURCE_DIR / "registros_EIS.mat"
    records = sio.loadmat(path, squeeze_me=True, struct_as_record=False)["registros"]
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per record (256 points; eis columns = "
            "frequency, Z', Z'', |Z|, phase). Label = ID-range source "
            "from Data detail.txt; the numeric code fields (device, "
            "electrode, sample, freq_range, excitation, v_i, origin) and "
            "the record id go to labels.csv (the code legend lives in "
            "the source paper)."
        ),
        source_slug=SOURCE_DIR,
    )
    companion = ["id,source,group_index,device,electrode,sample,freq_range,excitation,v_i,origin"]
    count = 0
    for position, record in enumerate(records):
        matrix = record.eis
        frequencies = [float(value) for value in matrix[:, 0]]
        impedance = [complex(float(re), float(im)) for re, im in zip(matrix[:, 1], matrix[:, 2])]
        identifier = record.id
        identifier = f"id{position + 1:04d}" if identifier in (None, "") else str(identifier)
        group = _label(position + 1)
        writer.add(identifier, group, frequencies, impedance, source=SOURCE_DIR)
        companion.append(
            ",".join(
                str(value) for value in (
                    identifier, group, position + 1, record.device, record.electrode,
                    record.sample, record.freq_range, record.excitation, record.v_i,
                    record.origin,
                )
            )
        )
        count += 1
    writer.notes += f" Records: {count}."
    directory = writer.write()
    (directory / "labels.csv").write_text("\n".join(companion) + "\n")
    return directory
