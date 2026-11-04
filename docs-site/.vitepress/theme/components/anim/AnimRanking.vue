<script setup lang="ts">
// Certification and ranking: uncertified fits leave the ranking; the rest are
// sorted by AICc (raw order), canonical duplicates merged, and the raw Top-5
// reported with ΔAICc and Akaike weights. The production policy then prefers
// the simplest model inside the parsimony window (ΔAICc ≤ 8).
const cycle = 13;
const at = (t: number) => (t / cycle).toFixed(3);
const models = [
  { code: "R0-p(R1,CPE1)-W1", k: 5, d: 24.0, ok: true },
  { code: "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1", k: 10, d: 0, ok: true },
  { code: "R0-p(R1,C1)", k: 3, d: 140, ok: false },
  { code: "R0-p(R1,CPE1)-p(R2,C2)-Wo1", k: 8, d: 3.1, ok: true },
  { code: "R0-p(R1,CPE1)-Wo1", k: 6, d: 9.4, ok: true },
  { code: "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1", k: 9, d: 1.3, ok: true },
  { code: "R0-p(R1,CPE1)-p(R2,CPE2)", k: 7, d: 12.8, ok: true },
];
const sorted = [...models.keys()]
  .filter((i) => models[i].ok)
  .sort((a, b) => models[a].d - models[b].d);
const rank = (i: number) => sorted.indexOf(i);
const row = (r: number) => 40 + r * 30;
const weights = (() => {
  const top = sorted.slice(0, 5);
  const raw = top.map((i) => Math.exp(-models[i].d / 2));
  const sum = raw.reduce((a, b) => a + b, 0);
  return Object.fromEntries(top.map((i, j) => [i, raw[j] / sum]));
})();
const barW = (d: number) => Math.max(4, 150 - d * 4.5);
// The production top-1: simplest certified model with ΔAICc ≤ 8.
const production = sorted
  .filter((i) => models[i].d <= 8)
  .sort((a, b) => models[a].k - models[b].k)[0];
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Certification and AICc ranking"
  >
    <text x="20" y="20" class="small">model (parameters)</text>
    <text x="356" y="20" class="small">ΔAICc · Akaike weight</text>

    <!-- window shading (appears with the sort) -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1"
        :keyTimes="`0;${at(5)};${at(5.4)};1`"
      />
      <rect
        x="12"
        :y="row(0) - 14"
        width="610"
        :height="30 * 3 - 4"
        rx="8"
        class="fa"
        opacity="0.1"
      />
      <path
        :d="`M8,${row(0) - 12} h-4 v${30 * 5 - 6} h4`"
        class="b"
        stroke-width="2"
      />
      <text x="20" y="248" class="small">bracket: raw Top-5 (certified, canonically unique, AICc order) · shaded: parsimony window</text>
    </g>

    <g v-for="(m, i) in models" :key="m.code">
      <animateTransform
        attributeName="transform"
        type="translate"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        :values="
          m.ok
            ? `0 ${row(i)};0 ${row(i)};0 ${row(rank(i))};0 ${row(rank(i))}`
            : `0 ${row(i)};0 ${row(i)};0 ${row(6)};0 ${row(6)}`
        "
        :keyTimes="`0;${at(3.2)};${at(4.6)};1`"
      />
      <g :opacity="1">
        <animate
          v-if="!m.ok"
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          values="1;1;0.3;0.3"
          :keyTimes="`0;${at(1.4)};${at(2)};1`"
        />
        <text x="20" y="4" class="mono" style="font-size: 11px">
          {{ m.code }} ({{ m.k }})
        </text>
        <rect
          x="356"
          y="-8"
          :width="barW(m.d)"
          height="14"
          rx="4"
          :class="m.ok ? 'fa' : 'fmuted'"
          opacity="0.75"
        />
        <text :x="362 + barW(m.d)" y="4" class="small">
          {{
            m.ok
              ? `${m.d.toFixed(1)}${weights[i] !== undefined ? ` · ${weights[i].toFixed(2)}` : ""}`
              : "not certified (rel. RMSE > 0.1)"
          }}
        </text>
      </g>
    </g>

    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1"
        :keyTimes="`0;${at(7.4)};${at(7.8)};1`"
      />
      <circle cx="342" :cy="row(rank(production))" r="7" class="fc" />
      <text
        x="342"
        :y="row(rank(production)) + 3.5"
        text-anchor="middle"
        style="font-size: 9px; fill: var(--anim-bg)"
      >
        P
      </text>
      <circle cx="342" :cy="row(0)" r="7" class="fb" />
      <text
        x="342"
        :y="row(0) + 3.5"
        text-anchor="middle"
        style="font-size: 9px; fill: var(--anim-bg)"
      >
        R
      </text>
      <text x="20" y="262" class="small">
        R raw top-1 (lowest AICc) · P production top-1 (simplest inside the
        window) — both are reported
      </text>
    </g>
  </svg>
</template>
