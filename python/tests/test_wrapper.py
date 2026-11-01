"""Tests of the Python interface.

Each backend is tested when it is available: the native extension needs
``maturin develop``; the CLI backend needs the built ``eis`` binary.
"""

import csv
import unittest
from pathlib import Path

import eis_infer

ROOT = Path(__file__).resolve().parents[2]
SPECTRUMS = [ROOT / "reproduction" / "data" / f"spectrum-0{i}.csv" for i in (1, 2, 3)]
SPECTRUM = SPECTRUMS[1]


def _cli_available() -> bool:
    try:
        eis_infer.find_binary()
        return True
    except eis_infer.EisBinaryNotFound:
        return False


NATIVE = eis_infer.native_module() is not None
CLI = _cli_available()


def _arrays(path: Path):
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    return (
        [float(r["frequency_hz"]) for r in rows],
        [complex(float(r["z_re"]), float(r["z_im"])) for r in rows],
    )


def _same(a, b) -> bool:
    return (
        [m.circuit for m in a.top5] == [m.circuit for m in b.top5]
        and all(abs(x.delta_aicc - y.delta_aicc) < 1e-9 for x, y in zip(a.top5, b.top5))
        and a.model_set_state == b.model_set_state
        and a.decision_status == b.decision_status
    )


class BackendContract:
    """Behaviour every backend must have; subclasses set ``backend``."""

    backend = "auto"

    def test_analyze_file_returns_a_typed_report(self) -> None:
        result = eis_infer.analyze_file(SPECTRUM, mode="quick", backend=self.backend)
        self.assertEqual(result.backend, self.backend)
        self.assertEqual([m.rank for m in result.top5], [1, 2, 3, 4, 5])
        self.assertIn(result.decision_status, {"valid", "qualified", "rejected"})
        self.assertTrue(result.model_set_state)
        self.assertEqual(len(result.spectrum()), 36)
        self.assertEqual(len(result.fitted_curve()), 36)

    def test_arrays_match_the_file(self) -> None:
        freqs, zs = _arrays(SPECTRUM)
        from_arrays = eis_infer.analyze(freqs, zs, mode="quick", backend=self.backend)
        from_file = eis_infer.analyze_file(SPECTRUM, mode="quick", backend=self.backend)
        self.assertTrue(_same(from_arrays, from_file))

    def test_the_same_seed_gives_the_same_answer(self) -> None:
        a = eis_infer.analyze_file(SPECTRUM, mode="quick", seed=7, backend=self.backend)
        b = eis_infer.analyze_file(SPECTRUM, mode="quick", seed=7, backend=self.backend)
        self.assertTrue(_same(a, b))

    def test_html_report_is_self_contained(self) -> None:
        result = eis_infer.analyze_file(SPECTRUM, mode="quick", backend=self.backend)
        html = eis_infer.render_html(result)
        self.assertIn("<svg", html)
        self.assertIn("Raw AICc Top-5", html)
        self.assertNotIn("http://", html)
        self.assertNotIn("https://", html)

    def test_a_spectrum_with_too_few_points_is_an_error(self) -> None:
        with self.assertRaises(eis_infer.EisRunError):
            eis_infer.analyze([1.0, 10.0], [1 + 0j, 1 + 0j], backend=self.backend)

    def test_length_mismatch_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            eis_infer.analyze([1.0, 2.0], [1 + 0j], backend=self.backend)

    def test_unknown_mode_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            eis_infer.analyze_file(SPECTRUM, mode="fast", backend=self.backend)


@unittest.skipUnless(NATIVE, "native extension not built (maturin develop)")
class NativeBackendTest(BackendContract, unittest.TestCase):
    backend = "native"

    def test_a_missing_file_is_an_error(self) -> None:
        with self.assertRaises(eis_infer.EisRunError):
            eis_infer.analyze_file(ROOT / "no-such-file.csv", backend="native")

    def test_a_zero_budget_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            eis_infer.analyze_file(SPECTRUM, mode="quick", multistarts=0, backend="native")


    def test_extended_diffusion_is_accepted(self) -> None:
        result = eis_infer.analyze_file(SPECTRUM, mode="quick", backend=self.backend, extended_diffusion=True)
        self.assertEqual([m.rank for m in result.top5], [1, 2, 3, 4, 5])


@unittest.skipUnless(CLI, "eis binary not built")
class CliBackendTest(BackendContract, unittest.TestCase):
    backend = "cli"


@unittest.skipUnless(NATIVE and CLI, "needs both the extension and the binary")
class ParityTest(unittest.TestCase):
    def test_native_and_cli_agree_on_every_smoke_spectrum_and_mode(self) -> None:
        for path in SPECTRUMS:
            for mode in ("diagnose", "quick", "full"):
                with self.subTest(spectrum=path.name, mode=mode):
                    native = eis_infer.analyze_file(path, mode=mode, backend="native")
                    cli = eis_infer.analyze_file(path, mode=mode, backend="cli")
                    self.assertTrue(_same(native, cli))

    def test_native_and_cli_agree_with_the_extended_elements(self) -> None:
        native = eis_infer.analyze_file(SPECTRUM, mode="quick", backend="native", extended_diffusion=True)
        cli = eis_infer.analyze_file(SPECTRUM, mode="quick", backend="cli", extended_diffusion=True)
        self.assertTrue(_same(native, cli))


class AutoBackendTest(unittest.TestCase):
    @unittest.skipUnless(NATIVE or CLI, "no backend available")
    def test_auto_prefers_the_native_extension(self) -> None:
        result = eis_infer.analyze_file(SPECTRUM, mode="quick")
        self.assertEqual(result.backend, "native" if NATIVE else "cli")

    def test_unknown_backend_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            eis_infer.analyze_file(SPECTRUM, backend="gpu")


if __name__ == "__main__":
    unittest.main()
