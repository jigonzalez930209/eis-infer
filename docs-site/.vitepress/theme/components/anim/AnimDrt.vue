<script setup lang="ts">
// Tikhonov-regularised NNLS on a log-τ grid. Sweeping λ goes from an
// over-smoothed single hump, through the L-curve corner (two resolved
// relaxations), to an over-fitted spiky solution. Peaks that persist across
// the grid (≥ 0.8) and lie inside the measured band seed the parameter
// boxes of the candidates.
const cycle = 10;
const at = (t: number) => (t / cycle).toFixed(3);
const N = 70;
const X0 = 330;
const X1 = 610;
const base = 220;
const gauss = (x: number, m: number, s: number, a: number) =>
  a * Math.exp(-((x - m) ** 2) / (2 * s * s));
const curve = (f: (x: number) => number) =>
  "M" +
  Array.from({ length: N }, (_, i) => {
    const x = -3.5 + (7 * i) / (N - 1);
    return `${(X0 + ((x + 3.5) / 7) * (X1 - X0)).toFixed(1)},${(base - f(x)).toFixed(1)}`;
  }).join(" L");
const smooth = curve((x) => gauss(x, 0, 1.4, 70));
const corner = curve((x) => gauss(x, -1.4, 0.45, 110) + gauss(x, 1.5, 0.5, 80));
const spiky = curve(
  (x) =>
    gauss(x, -1.8, 0.12, 125) +
    gauss(x, -1.0, 0.12, 90) +
    gauss(x, 1.2, 0.12, 120) +
    gauss(x, 1.9, 0.12, 70),
);
const xOf = (x: number) => X0 + ((x + 3.5) / 7) * (X1 - X0);
const nyq = Array.from({ length: 24 }, (_, i) => {
  const t = i / 23;
  const first = t < 0.5;
  const a = Math.PI * (first ? t / 0.5 : (t - 0.5) / 0.5);
  const cx = first ? 90 : 190;
  const r = first ? 45 : 55;
  return { x: cx - r * Math.cos(a), y: 200 - r * 0.9 * Math.sin(a) };
});
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Distribution of relaxation times under a regularisation sweep"
  >
    <text x="30" y="24" font-weight="600">two-arc spectrum</text>
    <line x1="30" y1="200" x2="270" y2="200" class="muted" />
    <circle
      v-for="(p, i) in nyq"
      :key="i"
      :cx="p.x"
      :cy="p.y"
      r="3.4"
      class="fb"
    />

    <text :x="X0" y="24" font-weight="600">γ(ln τ)</text>
    <line :x1="X0" :y1="base" :x2="X1" :y2="base" class="muted" />
    <rect
      :x="xOf(-3)"
      :y="base + 4"
      :width="xOf(3) - xOf(-3)"
      height="6"
      rx="3"
      class="fmuted"
      opacity="0.35"
    />
    <text :x="xOf(0)" :y="base + 26" text-anchor="middle" class="small">
      measured band (τ = 1 / 2πf)
    </text>

    <path :d="smooth" class="a" stroke-width="2.6">
      <animate
        attributeName="d"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        :values="`${smooth};${smooth};${corner};${corner};${spiky};${spiky};${corner};${corner}`"
        :keyTimes="`0;${at(1)};${at(2.5)};${at(4)};${at(5.2)};${at(6.2)};${at(7.4)};1`"
      />
    </path>

    <!-- λ indicator -->
    <text x="330" y="52" class="small">λ</text>
    <line
      x1="345"
      y1="48"
      x2="470"
      y2="48"
      class="grid"
      stroke-width="4"
      stroke-linecap="round"
    />
    <circle cx="460" cy="48" r="6" class="fc">
      <animate
        attributeName="cx"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="460;460;408;408;352;352;408;408"
        :keyTimes="`0;${at(1)};${at(2.5)};${at(4)};${at(5.2)};${at(6.2)};${at(7.4)};1`"
      />
    </circle>
    <text x="345" y="66" class="small">large λ: over-smoothed · corner · small λ: spiky</text>

    <!-- selected peaks -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1"
        :keyTimes="`0;${at(7.6)};${at(8)};1`"
      />
      <line
        :x1="xOf(-1.4)"
        :y1="base - 116"
        :x2="xOf(-1.4)"
        :y2="base"
        class="d"
        stroke-dasharray="3 3"
      />
      <line
        :x1="xOf(1.5)"
        :y1="base - 86"
        :x2="xOf(1.5)"
        :y2="base"
        class="d"
        stroke-dasharray="3 3"
      />
      <text 
        :x="xOf(0.05)"
        y="90" text-anchor="middle" class="small">
        L-curve corner: 2 persistent in-band peaks → τ boxes
      </text>
    </g>
  </svg>
</template>
