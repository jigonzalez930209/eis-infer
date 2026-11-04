# Python API

```python
import eis_infer
```

The package (Python ≥ 3.9, no dependencies) returns the same typed result
whichever backend runs the engine:

| backend | selected when | notes |
| --- | --- | --- |
| `native` | the extension `eis_infer._eis_infer` is installed | in-process; nothing written to disk |
| `cli` | otherwise, or when `output`/`extra_args` are given | runs the `eis` binary; keeps the run directory |

`backend="auto"` (the default) prefers the native extension; force one with
`backend="native"` or `backend="cli"`.

## `analyze`

```python
eis_infer.analyze(
    frequency_hz: Iterable[float],
    impedance: Iterable[complex],
    *,
    mode: str = "quick",                 # "diagnose" | "quick" | "full"
    backend: str = "auto",               # "auto" | "native" | "cli"
    multistarts: int | None = None,      # starts per candidate (mode default)
    seed: int | None = None,             # root seed (42)
    extended_diffusion: bool = False,    # allow Wog, Wsg, Gf, Gs, Wsph
    output: str | os.PathLike | None = None,   # keep the run directory (cli)
    binary: str | os.PathLike | None = None,   # path to `eis` (cli)
    extra_args: Sequence[str] = (),      # extra CLI flags (cli)
    timeout: float | None = None,        # seconds (cli)
) -> Analysis
```

Frequencies in Hz; impedance as complex numbers in ohms with capacitive arcs
at `Z'' < 0`. Arrays go through the same ingestion as a CSV file.

```python
import math
f = [10 ** (-2 + 7 * i / 49) for i in range(50)]
z = [10 + 100 / (1 + 1j * 2 * math.pi * x * 100 * 1e-5) for x in f]

result = eis_infer.analyze(f, z, mode="quick", seed=42)
result.top5[0].circuit     # 'R0-p(R1,C1)'
```

NumPy arrays work as any iterable.

## `analyze_file`

```python
eis_infer.analyze_file(path, *, mode="quick", backend="auto", multistarts=None,
                       seed=None, extended_diffusion=False, output=None,
                       binary=None, extra_args=(), timeout=None) -> Analysis
```

Analyses a CSV or instrument export with the [ingestion rules](/guide/input-formats)
of the CLI, including the `<file>.metadata.json` sidecar.

```python
result = eis_infer.analyze_file("reproduction/data/spectrum-02.csv", mode="full")
```

Flags without a keyword argument go through `extra_args` (binary backend):

```python
result = eis_infer.analyze_file(
    "data.csv", mode="full", backend="cli", output="runs/split",
    extra_args=["--split-scheme", "low-tail", "--reference-expression", "R0-p(R1,CPE1)-Wo1"],
)
```

## `Analysis`

| attribute | type | meaning |
| --- | --- | --- |
| `decision_status` | `str` | `valid`, `qualified` or `rejected` |
| `abstained` | `bool` | the engine withheld a selection |
| `selected_circuit` | `str \| None` | the production choice |
| `reason` | `str \| None` | why the decision is qualified or rejected |
| `model_set_state` | `str` | the [decision state](/guide/decision-states), snake case |
| `reason_codes` | `list[str]` | reason codes of the state |
| `top5` | `list[ModelEntry]` | the raw Top-5 in AICc order |
| `report` | `dict` | the full result contract (`report.json`) |
| `backend` | `str` | `native` or `cli` |
| `run_dir` | `Path \| None` | the run directory (binary backend) |

| method | returns |
| --- | --- |
| `write_html(path)` | writes a self-contained HTML report (decision, Top-5, Nyquist and Bode) and returns the path |
| `spectrum()` | the normalised spectrum as `[(frequency_hz, complex)]` |
| `fitted_curve(circuit=None)` | the model impedance of a raw Top-5 circuit (default: the first) at the measured frequencies, or `None` |

::: tip `selected_circuit` and `top5[0]`
`top5[0]` is the raw AICc winner; `selected_circuit` is the production choice,
the simplest model inside the parsimony window. They can differ, and both are
part of the answer.
:::

## `ModelEntry`

| attribute | type |
| --- | --- |
| `rank` | `int` |
| `circuit` | `str` |
| `canonical` | `str` |
| `delta_aicc` | `float` |
| `relative_rmse` | `float` |
| `parameters` | `int` |
| `certified` | `bool` |
| `identifiable` | `bool` |

## Helpers

| function | purpose |
| --- | --- |
| `render_html(result) -> str` | the HTML of `write_html`, as a string |
| `find_binary(binary=None) -> Path` | locate `eis`: the argument, `EIS_BIN`, the repository build, `PATH` |
| `native_module()` | the compiled extension, or `None` |

## Exceptions

| exception | raised when |
| --- | --- |
| `EisBinaryNotFound` | the binary backend is needed and no `eis` executable was found |
| `EisRunError` | the engine failed (invalid input, unreadable file, analysis error) |
| `ValueError` | an unknown `mode` or `backend` |
| `ImportError` | `backend="native"` without the compiled extension |

`EisBinaryNotFound` and `EisRunError` derive from `RuntimeError`. An abstention is **not** an exception: it is
a result with `abstained = True` and a reason.

## The native module

`eis_infer._eis_infer` is the PyO3 extension (`crates/eis-py`). The package
wraps it; direct use is rarely needed.

| function | returns |
| --- | --- |
| `analyze_arrays(frequency_hz, z_re, z_im, mode="quick", multistarts=None, seed=None, extended_diffusion=False)` | a JSON string with `report`, `spectrum` and `curves` |
| `analyze_file(path, mode="quick", multistarts=None, seed=None, extended_diffusion=False)` | the same JSON |
| `engine_version()` | the engine version string |

Invalid arguments raise `ValueError`; analysis failures `RuntimeError`.
