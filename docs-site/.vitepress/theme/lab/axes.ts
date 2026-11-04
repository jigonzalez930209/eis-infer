// Axis helpers shared by the playground plots: round ticks on a linear axis,
// decades on a log axis, and short labels.

/** Ticks between `a` and `b`; on a log axis `a` and `b` are log10 values. */
export function ticks(a: number, b: number, log: boolean): number[] {
  if (log) {
    const out: number[] = [];
    for (let k = Math.ceil(a - 1e-9); k <= Math.floor(b + 1e-9); k++) out.push(10 ** k);
    return out.length ? out : [10 ** a, 10 ** b];
  }
  const raw = (b - a) / 5 || 1;
  const mag = 10 ** Math.floor(Math.log10(raw));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((s) => s >= raw) ?? mag * 10;
  const out: number[] = [];
  for (let v = Math.ceil(a / step) * step; v <= b + 1e-12; v += step) out.push(+v.toFixed(12));
  return out;
}

export function fmt(v: number): string {
  if (v === 0) return "0";
  const a = Math.abs(v);
  if (a >= 1e4 || a < 1e-2) return v.toExponential(0);
  return String(+v.toPrecision(3));
}
