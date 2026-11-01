"""Python interface to the EIS-Infer engine.

The engine is Rust. With the compiled extension (``eis_infer._eis_infer``) it runs
in-process; from a source checkout it drives the ``eis`` binary instead. Both
return the same typed report. Capacitive arcs have ``Z'' < 0``.

    import eis_infer
    result = eis_infer.analyze(frequency_hz, impedance, mode="full")
    result.model_set_state, [m.circuit for m in result.top5]
    result.write_html("report.html")
"""

from ._run import (
    Analysis,
    EisBinaryNotFound,
    EisRunError,
    ModelEntry,
    analyze,
    analyze_file,
    find_binary,
    native_module,
)
from .html import render_html

__all__ = [
    "Analysis",
    "EisBinaryNotFound",
    "EisRunError",
    "ModelEntry",
    "analyze",
    "analyze_file",
    "find_binary",
    "native_module",
    "render_html",
]
__version__ = "0.2.0"
