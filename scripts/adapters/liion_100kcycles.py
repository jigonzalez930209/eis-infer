"""Bank for the lithium-ion capacitor EIS set (`data/real/liion-100kcycles/`).

Source: Figshare `32787192` — `LIC_Dataset.mat` (MATLAB v7.3/HDF5) with
`Dataset/<manufacturer>/<SOH_xxx>/<SOC_yy>/{frequency, real_impedance,
imaginary_impedance, magnitude, phase}` leaves: Capxx (15 SOH levels),
Vinatech (21) and Eaton (21), each at the 21 SoC levels 0-100 %, 52
log-spaced frequencies 0.01 Hz-20 kHz (`imaginary_impedance` is the
signed Z'' as measured — checked against the stored phase column:
`phase = atan2(Zim, Zre)`). id = `<mfr>_<soh>_<soc>`, label =
`<mfr>-<soh>` (`SOH_100_00` = 100.00 %). The `.csv files.rar` mirror is
not extracted (no `.rar` tooling on the workstations) and the Nyquist
jpg is a figure. Runs on the Autoeis venv (h5py):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters liion-100kcycles
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "liion-100kcycles"
SOURCE = (
    "Figshare 10.6084/m9.figshare.32787192 (lithium-ion capacitor EIS: "
    "Capxx / Vinatech / Eaton x SOH x SOC, LIC_Dataset.mat v7.3)"
)
LEAVES = ("frequency", "real_impedance", "imaginary_impedance")


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import h5py

    archive = DATA / SLUG / "LIC_Dataset.mat"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per (manufacturer, SOH, SoC) entry (52 points, "
            "0.01 Hz-20 kHz). imaginary_impedance is the signed Z'' as "
            "measured (math convention, verified against the phase "
            "column); ids carry the source directory names, labels are "
            "`<manufacturer>-<SOH directory>` (SOH_100_00 = 100.00 %). "
            "The .csv files.rar mirror stays packed; the magnitude/phase "
            "leaves are derivable and not stored."
        ),
    )
    count = 0
    with h5py.File(archive) as handle:
        root = handle["Dataset"]
        for manufacturer in sorted(root.keys()):
            for soh in sorted(root[manufacturer].keys()):
                for soc in sorted(root[manufacturer][soh].keys()):
                    entry = root[manufacturer][soh][soc]
                    missing = [name for name in LEAVES if name not in entry]
                    if missing:
                        raise RuntimeError(
                            f"{manufacturer}/{soh}/{soc}: missing {missing}"
                        )
                    frequencies = entry[LEAVES[0]][...].ravel().tolist()
                    real = entry[LEAVES[1]][...].ravel().tolist()
                    imag = entry[LEAVES[2]][...].ravel().tolist()
                    if not (len(frequencies) == len(real) == len(imag)):
                        raise RuntimeError(
                            f"{manufacturer}/{soh}/{soc}: ragged entry"
                        )
                    writer.add(
                        f"{manufacturer}_{soh}_{soc}",
                        f"{manufacturer}-{soh}",
                        frequencies,
                        [complex(re, im) for re, im in zip(real, imag)],
                    )
                    count += 1
    if count == 0:
        raise RuntimeError("no spectra parsed; is data/real/liion-100kcycles present?")
    return writer.write()
