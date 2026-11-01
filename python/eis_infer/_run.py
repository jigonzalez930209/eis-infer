"""Run the engine (native extension or the ``eis`` binary) and parse its report."""

from __future__ import annotations

import csv
import json
import os
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence

MODES = ("diagnose", "quick", "full")
BACKENDS = ("auto", "native", "cli")

Curve = "list[tuple[float, complex]]"


class EisBinaryNotFound(RuntimeError):
    """The ``eis`` executable could not be located."""


class EisRunError(RuntimeError):
    """The engine failed."""


def native_module():
    """The compiled extension, or ``None`` when the package runs from source."""
    try:
        from . import _eis_infer
    except ImportError:
        return None
    return _eis_infer


def find_binary(binary: str | os.PathLike | None = None) -> Path:
    """Locate the engine: explicit path, ``EIS_BIN``, the repository build, ``PATH``."""
    candidates: list[str | os.PathLike | None] = [binary, os.environ.get("EIS_BIN")]
    for parent in Path(__file__).resolve().parents:
        candidates.append(parent / "target" / "release" / "eis")
    candidates.append(shutil.which("eis"))
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return Path(candidate)
    raise EisBinaryNotFound(
        "eis binary not found; build it with `cargo build --release -p eis-pipeline --bin eis` "
        "or set EIS_BIN"
    )


@dataclass(frozen=True)
class ModelEntry:
    """One model of the raw Top-5."""

    rank: int
    circuit: str
    canonical: str
    delta_aicc: float
    relative_rmse: float
    parameters: int
    certified: bool
    identifiable: bool


@dataclass
class Analysis:
    """Typed view of the result report plus the raw dictionary."""

    decision_status: str
    abstained: bool
    selected_circuit: str | None
    reason: str | None
    model_set_state: str
    reason_codes: list[str]
    top5: list[ModelEntry]
    report: dict
    backend: str
    run_dir: Path | None = None
    _spectrum: list | None = None
    _curves: dict | None = None

    def write_html(self, path: str | os.PathLike) -> Path:
        """Write a self-contained HTML report."""
        from .html import render_html

        target = Path(path)
        target.write_text(render_html(self), encoding="utf-8")
        return target

    def spectrum(self) -> list[tuple[float, complex]]:
        """The normalised spectrum used by the engine."""
        return list(self._spectrum or [])

    def fitted_curve(self, circuit: str | None = None) -> list[tuple[float, complex]] | None:
        """Model impedance of a raw Top-5 circuit (default: the first), or ``None``."""
        circuit = circuit or (self.top5[0].circuit if self.top5 else None)
        curve = (self._curves or {}).get(circuit)
        return list(curve) if curve else None


def _entries(report: dict) -> list[ModelEntry]:
    return [
        ModelEntry(
            rank=int(m["rank_raw"]),
            circuit=m["circuit"],
            canonical=m["canonical"],
            delta_aicc=float(m["delta_aicc"]),
            relative_rmse=float(m["relative_rmse"]),
            parameters=int(m["parameters"]),
            certified=bool(m["certified"]),
            identifiable=bool(m["identifiable"]),
        )
        for m in report["ranking"]["raw_top5"]["models"]
    ]


def _build(report: dict, backend: str, spectrum, curves, run_dir: Path | None) -> Analysis:
    decision = report["decision"]
    model_set = report.get("model_set_decision") or {}
    return Analysis(
        decision_status=decision["status"],
        abstained=bool(decision["abstain"]),
        selected_circuit=decision.get("selected_circuit"),
        reason=decision.get("reason"),
        model_set_state=model_set.get("state", ""),
        reason_codes=list(model_set.get("reason_codes", [])),
        top5=_entries(report),
        report=report,
        backend=backend,
        run_dir=run_dir,
        _spectrum=spectrum,
        _curves=curves,
    )


def _from_bundle(text: str) -> Analysis:
    bundle = json.loads(text)
    spectrum = [(f, complex(re, im)) for f, re, im in bundle["spectrum"]]
    curves = {
        circuit: [(f, complex(re, im)) for f, re, im in points]
        for circuit, points in bundle["curves"].items()
    }
    return _build(bundle["report"], "native", spectrum, curves, None)


def _from_run_dir(run_dir: Path) -> Analysis:
    report = json.loads((run_dir / "report.json").read_text())
    with (run_dir / "normalized_spectrum.csv").open(newline="") as handle:
        spectrum = [
            (float(r["frequency_hz"]), complex(float(r["z_re"]), float(r["z_im"])))
            for r in csv.DictReader(handle)
        ]
    observed = dict(spectrum)
    curves: dict = {}
    for path in sorted((run_dir / "fits").glob("*.json")):
        fit = json.loads(path.read_text())
        curves[fit["circuit"]] = [
            (r["frequency_hz"], observed[r["frequency_hz"]] - complex(r["residual_re"], r["residual_im"]))
            for r in fit.get("residuals", [])
            if r["frequency_hz"] in observed
        ]
    return _build(report, "cli", spectrum, curves, run_dir)


def _run_cli(path, mode, output, binary, extra_args, timeout) -> Analysis:
    import weakref

    owned = output is None
    run_dir = Path(tempfile.mkdtemp(prefix="eis-infer-")) if owned else Path(output)
    command = [str(find_binary(binary)), "analyze", "--input", str(path), "--output", str(run_dir), "--mode", mode, *extra_args]
    result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
    if result.returncode != 0:
        if owned:
            shutil.rmtree(run_dir, ignore_errors=True)
        raise EisRunError(result.stderr.strip() or f"eis exited with {result.returncode}")
    analysis = _from_run_dir(run_dir)
    if owned:
        weakref.finalize(analysis, shutil.rmtree, str(run_dir), True)
    return analysis


def _choose(backend: str, needs_cli: bool):
    if backend not in BACKENDS:
        raise ValueError(f"backend must be one of {BACKENDS}")
    native = None if (backend == "cli" or needs_cli) else native_module()
    if backend == "native" and native is None:
        raise ImportError("the native extension eis_infer._eis_infer is not installed")
    return native


def _check_mode(mode: str) -> None:
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")


def analyze_file(
    path: str | os.PathLike,
    *,
    mode: str = "quick",
    backend: str = "auto",
    multistarts: int | None = None,
    seed: int | None = None,
    extended_diffusion: bool = False,
    output: str | os.PathLike | None = None,
    binary: str | os.PathLike | None = None,
    extra_args: Sequence[str] = (),
    timeout: float | None = None,
) -> Analysis:
    """Analyse a CSV/instrument file.

    ``backend="auto"`` uses the native extension when installed and the ``eis``
    binary otherwise. ``output`` and ``extra_args`` need the binary (the native
    backend keeps nothing on disk); ``multistarts``, ``seed`` and
    ``extended_diffusion`` (the opt-in elements Wog, Wsg, Gf, Gs, Wsph) work
    with both.
    """
    _check_mode(mode)
    needs_cli = output is not None or bool(extra_args)
    native = _choose(backend, needs_cli)
    if native is not None:
        try:
            return _from_bundle(native.analyze_file(str(path), mode, multistarts, seed, extended_diffusion))
        except RuntimeError as error:
            raise EisRunError(str(error)) from error
    args = list(extra_args)
    if multistarts is not None:
        args += ["--multistarts", str(multistarts)]
    if seed is not None:
        args += ["--seed", str(seed)]
    if extended_diffusion:
        args.append("--extended-diffusion")
    return _run_cli(path, mode, output, binary, args, timeout)


def analyze(
    frequency_hz: Iterable[float],
    impedance: Iterable[complex],
    *,
    mode: str = "quick",
    backend: str = "auto",
    multistarts: int | None = None,
    seed: int | None = None,
    extended_diffusion: bool = False,
    output: str | os.PathLike | None = None,
    binary: str | os.PathLike | None = None,
    extra_args: Sequence[str] = (),
    timeout: float | None = None,
) -> Analysis:
    """Analyse arrays: frequencies in Hz and complex impedance in ohms (capacitive ``Z'' < 0``)."""
    freqs, zs = [float(f) for f in frequency_hz], [complex(z) for z in impedance]
    if len(freqs) != len(zs):
        raise ValueError("frequency_hz and impedance must have the same length")
    _check_mode(mode)
    needs_cli = output is not None or bool(extra_args)
    native = _choose(backend, needs_cli)
    if native is not None:
        try:
            return _from_bundle(
                native.analyze_arrays(
                    freqs, [z.real for z in zs], [z.imag for z in zs], mode, multistarts, seed, extended_diffusion
                )
            )
        except RuntimeError as error:
            raise EisRunError(str(error)) from error
    with tempfile.TemporaryDirectory(prefix="eis-infer-in-") as workdir:
        source = Path(workdir) / "spectrum.csv"
        with source.open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["frequency_hz", "z_re", "z_im"])
            for f, z in zip(freqs, zs):
                writer.writerow([repr(f), repr(z.real), repr(z.imag)])
        return analyze_file(
            source, mode=mode, backend="cli", multistarts=multistarts, seed=seed,
            extended_diffusion=extended_diffusion,
            output=output, binary=binary, extra_args=extra_args, timeout=timeout,
        )
