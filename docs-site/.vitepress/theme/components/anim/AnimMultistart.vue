<script setup lang="ts">
// Two-phase multistart: log-uniform starts inside the parameter boxes; every
// start is screened with a few Levenberg–Marquardt iterations; the best basins
// are refined to convergence; the best refined solution is kept and the
// basins are clustered for the report.
const cycle = 12;
const at = (t: number) => (t / cycle).toFixed(3);
const G = { x: 250, y: 150 };
const L = { x: 470, y: 110 };
let seed = 7;
const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const starts = Array.from({ length: 34 }, () => {
  const x = 70 + rand() * 520;
  const y = 40 + rand() * 190;
  const dG = Math.hypot(x - G.x, (y - G.y) * 1.6);
  const dL = Math.hypot(x - L.x, (y - L.y) * 1.6) * 0.8;
  const target = dG < dL ? G : L;
  const screened = { x: x + (target.x - x) * 0.6, y: y + (target.y - y) * 0.6 };
  return {
    x,
    y,
    target,
    screened,
    cost: Math.min(dG, dL * 1.4) + (target === L ? 60 : 0),
  };
});
const refined = new Set(
  [...starts.keys()]
    .sort((a, b) => starts[a].cost - starts[b].cost)
    .slice(0, 8),
);
const phase = (t0: number, t1: number) => ({
  values: "0;0;1;1;0;0",
  keyTimes: `0;${at(t0)};${at(t0 + 0.3)};${at(t1)};${at(t1 + 0.3)};1`,
});
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Two-phase multistart fitting"
  >
    <rect x="60" y="30" width="540" height="210" rx="8" class="grid" />
    <text x="64" y="256" class="small">
      parameter boxes (log scale) — one axis per parameter, two shown
    </text>
    <ellipse
      v-for="k in 4"
      :key="`g${k}`"
      :cx="G.x"
      :cy="G.y"
      :rx="k * 34"
      :ry="k * 21"
      class="grid"
    />
    <ellipse
      v-for="k in 3"
      :key="`l${k}`"
      :cx="L.x"
      :cy="L.y"
      :rx="k * 24"
      :ry="k * 15"
      class="grid"
    />

    <g v-for="(s, i) in starts" :key="i">
      <circle r="3.2" :class="refined.has(i) ? 'fb' : 'fmuted'">
        <animate
          attributeName="cx"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          :values="
            refined.has(i)
              ? `${s.x};${s.x};${s.screened.x};${s.screened.x};${s.target.x};${s.target.x}`
              : `${s.x};${s.x};${s.screened.x};${s.screened.x}`
          "
          :keyTimes="
            refined.has(i)
              ? `0;${at(2.6)};${at(4.4)};${at(6.4)};${at(8)};1`
              : `0;${at(2.6)};${at(4.4)};1`
          "
        />
        <animate
          attributeName="cy"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          :values="
            refined.has(i)
              ? `${s.y};${s.y};${s.screened.y};${s.screened.y};${s.target.y};${s.target.y}`
              : `${s.y};${s.y};${s.screened.y};${s.screened.y}`
          "
          :keyTimes="
            refined.has(i)
              ? `0;${at(2.6)};${at(4.4)};${at(6.4)};${at(8)};1`
              : `0;${at(2.6)};${at(4.4)};1`
          "
        />
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          :values="refined.has(i) ? '0;1;1' : '0;1;1;0.35;0.35'"
          :keyTimes="
            refined.has(i)
              ? `0;${at(0.2 + i * 0.05)};1`
              : `0;${at(0.2 + i * 0.05)};${at(6.2)};${at(6.6)};1`
          "
        />
      </circle>
    </g>

    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1"
        :keyTimes="`0;${at(8.2)};${at(8.6)};1`"
      />
      <path
        :d="`M${G.x},${G.y - 13} l3.8,7.8 8.6,1.2 -6.2,6 1.5,8.5 -7.7,-4 -7.7,4 1.5,-8.5 -6.2,-6 8.6,-1.2z`"
        class="fc"
      />
      <text :x="G.x" :y="G.y + 32" text-anchor="middle" font-weight="600">
        best basin
      </text>
      <text :x="L.x" :y="L.y + 40" text-anchor="middle" class="small">
        local basin (recorded, not selected)
      </text>
    </g>

    <!-- phase captions -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="phase(0.1, 2.4)"
      />
      <text x="330" y="22" text-anchor="middle" font-weight="600">
        1. log-uniform starts inside the boxes (1 024 in production)
      </text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="phase(2.6, 6.2)"
      />
      <text x="330" y="22" text-anchor="middle" font-weight="600">
        2. screening: up to 32 LM iterations per start
      </text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="phase(6.4, 8.1)"
      />
      <text x="330" y="22" text-anchor="middle" font-weight="600">
        3. refinement: the 16 best basins, up to 100 LM iterations
      </text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1"
        :keyTimes="`0;${at(8.2)};${at(8.5)};1`"
      />
      <text x="330" y="22" text-anchor="middle" font-weight="600">
        4. best refined fit kept; basins clustered for the report
      </text>
    </g>
  </svg>
</template>
