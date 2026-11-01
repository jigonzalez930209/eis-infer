"""Self-contained HTML report for an :class:`Analysis` (no external resources)."""

from __future__ import annotations

import cmath
import math
from html import escape
from typing import TYPE_CHECKING, Sequence

if TYPE_CHECKING:  # pragma: no cover
    from ._run import Analysis

W, H, PAD = 360, 260, 42

CSS = """
:root{--bg:#fff;--fg:#1c2330;--muted:#5b6575;--line:#d5dae3;--data:#2a6fb0;--fit:#d2561b;--warn:#a15c00}
@media (prefers-color-scheme:dark){:root{--bg:#10151d;--fg:#e6eaf0;--muted:#9aa5b5;--line:#2c3544;--data:#6aa9e6;--fit:#f08a54;--warn:#e0a24a}}
body{background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif;margin:0 auto;max-width:960px;padding:24px 16px}
h1{font-size:1.4rem;margin:0 0 4px}h2{font-size:1.05rem;margin:28px 0 8px}
.muted{color:var(--muted)}.badge{display:inline-block;border:1px solid var(--line);border-radius:6px;padding:1px 8px;margin-right:6px}
table{border-collapse:collapse;width:100%;font-size:.9rem}th,td{border-bottom:1px solid var(--line);padding:5px 8px;text-align:left}
td.n{text-align:right;font-variant-numeric:tabular-nums}code{font-size:.85rem}
.plots{display:flex;flex-wrap:wrap;gap:12px}.plots svg{flex:1 1 280px;max-width:300px;height:auto}
svg text{fill:var(--muted);font:10px system-ui,sans-serif}svg .ax{stroke:var(--line)}
"""


def _scale(values: Sequence[float], lo: float, hi: float, log: bool = False):
    vals = [math.log10(v) for v in values] if log else list(values)
    a, b = min(vals), max(vals)
    span = (b - a) or 1.0
    return [lo + (v - a) / span * (hi - lo) for v in vals], (a, b)


def _plot(title: str, xs, ys, fit_xs, fit_ys, xlabel: str, ylabel: str, logx=False, logy=False, equal=False) -> str:
    allx, ally = list(xs) + list(fit_xs or []), list(ys) + list(fit_ys or [])
    if logx:
        allx = [v for v in allx if v > 0]
    if logy:
        ally = [v for v in ally if v > 0]
    if not allx or not ally:
        return ""
    ax = (min(allx), max(allx)) if not logx else (math.log10(min(allx)), math.log10(max(allx)))
    ay = (min(ally), max(ally)) if not logy else (math.log10(min(ally)), math.log10(max(ally)))
    if equal:
        span = max(ax[1] - ax[0], ay[1] - ay[0]) or 1.0
        ax, ay = (ax[0], ax[0] + span), (ay[0], ay[0] + span)

    def mx(v):
        v = math.log10(v) if logx else v
        return PAD + (v - ax[0]) / ((ax[1] - ax[0]) or 1.0) * (W - PAD - 10)

    def my(v):
        v = math.log10(v) if logy else v
        return H - PAD - (v - ay[0]) / ((ay[1] - ay[0]) or 1.0) * (H - PAD - 14)

    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}">',
           f'<text x="{PAD}" y="11">{escape(title)}</text>',
           f'<line class="ax" x1="{PAD}" y1="{H-PAD}" x2="{W-10}" y2="{H-PAD}"/><line class="ax" x1="{PAD}" y1="14" x2="{PAD}" y2="{H-PAD}"/>']
    if fit_xs:
        pts = " ".join(f"{mx(x):.1f},{my(y):.1f}" for x, y in zip(fit_xs, fit_ys) if (not logx or x > 0) and (not logy or y > 0))
        out.append(f'<polyline fill="none" stroke="var(--fit)" stroke-width="1.6" points="{pts}"/>')
    for x, y in zip(xs, ys):
        if (logx and x <= 0) or (logy and y <= 0):
            continue
        out.append(f'<circle cx="{mx(x):.1f}" cy="{my(y):.1f}" r="2.4" fill="var(--data)"/>')
    out.append(f'<text x="{W/2:.0f}" y="{H-8}" text-anchor="middle">{escape(xlabel)}</text>')
    out.append(f'<text x="12" y="{H/2:.0f}" transform="rotate(-90 12 {H/2:.0f})" text-anchor="middle">{escape(ylabel)}</text>')
    out.append("</svg>")
    return "".join(out)


def _plots(result: "Analysis") -> str:
    data = result.spectrum()
    fit = result.fitted_curve()
    f = [p[0] for p in data]
    z = [p[1] for p in data]
    ff = [p[0] for p in fit] if fit else None
    fz = [p[1] for p in fit] if fit else None
    nyq = _plot("Nyquist", [v.real for v in z], [-v.imag for v in z],
                [v.real for v in fz] if fz else None, [-v.imag for v in fz] if fz else None,
                "Z′ (Ω)", "−Z″ (Ω)", equal=True)
    mag = _plot("Bode magnitude", f, [abs(v) for v in z], ff, [abs(v) for v in fz] if fz else None,
                "frequency (Hz)", "|Z| (Ω)", logx=True, logy=True)
    pha = _plot("Bode phase", f, [-math.degrees(cmath.phase(v)) for v in z], ff,
                [-math.degrees(cmath.phase(v)) for v in fz] if fz else None, "frequency (Hz)", "−phase (°)", logx=True)
    legend = ('<p class="muted">Blue: measured. Orange: top-ranked model.</p>' if fit
              else '<p class="muted">Blue: measured. No fitted curve available for the top-ranked model.</p>')
    return f'<div class="plots">{nyq}{mag}{pha}</div>{legend}'


def render_html(result: "Analysis") -> str:
    """Render the decision, the raw Top-5 and the spectrum as one HTML document."""
    rows = "".join(
        f"<tr><td class='n'>{m.rank}</td><td><code>{escape(m.circuit)}</code></td>"
        f"<td class='n'>{m.delta_aicc:.2f}</td><td class='n'>{m.relative_rmse:.3g}</td>"
        f"<td class='n'>{m.parameters}</td><td>{'yes' if m.certified else 'no'}</td>"
        f"<td>{'yes' if m.identifiable else 'no'}</td></tr>"
        for m in result.top5
    )
    reasons = ", ".join(f"<code>{escape(c)}</code>" for c in result.reason_codes) or "none"
    selected = escape(result.selected_circuit) if result.selected_circuit else "none (abstention)"
    reason = f"<p class='muted'>{escape(result.reason)}</p>" if result.reason else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>EIS-Infer report</title><style>{CSS}</style></head><body>
<h1>EIS-Infer report</h1>
<p><span class="badge">decision: {escape(result.decision_status)}</span>
<span class="badge">model-set state: {escape(result.model_set_state or 'n/a')}</span></p>
<p>Selected circuit: <code>{selected}</code>. Reason codes: {reasons}.</p>{reason}
<h2>Spectrum and top-ranked model</h2>{_plots(result)}
<h2>Raw AICc Top-5</h2>
<table><thead><tr><th>rank</th><th>circuit</th><th>ΔAICc</th><th>rel. RMSE</th><th>k</th><th>certified</th><th>identifiable</th></tr></thead><tbody>{rows}</tbody></table>
<p class="muted">The Top-5 is a set of competing hypotheses ordered by AICc after certification. It is not a probability of truth, and the model-set state is descriptive, not calibrated.</p>
</body></html>
"""
