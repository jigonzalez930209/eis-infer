<script setup lang="ts">
// Prediction envelope: the Top-5 models are fitted on the training
// frequencies only and evaluated on the held-out ones. At each held-out point
// the decision spread is |ΔZ| / |Z_median| (complex spread over the modulus of
// the median). Phase 1: interleaved held-out points inside the band — the
// models agree. Phase 2: a low-frequency tail — an extrapolation where they
// fan out.
const cycle = 12;
const at = (t: number) => (t / cycle).toFixed(3);
const X = (u: number) => 50 + ((u + 2) / 7) * 540; // u = log10 f, −2 … 5
const Y = (v: number) => 230 - v * 0.85;
const base = (u: number) => 30 + 110 / (1 + Math.exp(1.7 * (u - 1.2)));
const tails = [0, 20, 45, 75, 110];
const model = (j: number, u: number) =>
  base(u) + tails[j] * Math.max(0, -1.4 - u) ** 1.3;
const curve = (j: number) =>
  "M" +
  Array.from({ length: 80 }, (_, i) => {
    const u = -2 + (7 * i) / 79;
    return `${X(u).toFixed(1)},${Y(model(j, u)).toFixed(1)}`;
  }).join(" L");
const freqs = Array.from({ length: 29 }, (_, i) => -2 + (7 * i) / 28);
const heldInterleaved = (i: number) => i % 5 === 3;
const heldTail = (i: number) => i < 6;
const colours = ["a", "b", "c", "d", "ink"];
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Prediction envelope on held-out frequencies"
  >
    <line x1="50" y1="230" x2="590" y2="230" class="muted" />
    <text x="590" y="246" text-anchor="end" class="small">log₁₀ f</text>
    <text x="54" y="24" class="small">|Z|</text>
    <path
      v-for="j in 5"
      :key="j"
      :d="curve(j - 1)"
      :class="colours[j - 1]"
      stroke-width="1.8"
      opacity="0.85"
    />

    <!-- phase 1: interleaved -->
    <g>
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="1;1;0;0;1"
        :keyTimes="`0;${at(5.6)};${at(6)};${at(11.6)};1`"
      />
      <circle
        v-for="(u, i) in freqs"
        :key="i"
        :cx="X(u)"
        :cy="Y(model(0, u))"
        r="4"
        :class="heldInterleaved(i) ? 'fbg d' : 'fink'"
        :stroke-width="heldInterleaved(i) ? 2 : 0"
      />
      <text x="330" y="24" text-anchor="middle" font-weight="600">
        interleaved held-out points (in band)
      </text>
      <text x="330" y="40" text-anchor="middle" class="small">
        max |ΔZ| / |Z| ≈ 0.00 ≤ 0.20 → competitors predict alike
      </text>
    </g>
    <!-- phase 2: low tail -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1;0"
        :keyTimes="`0;${at(5.8)};${at(6.2)};${at(11.6)};1`"
      />
      <rect
        :x="X(-2) - 8"
        y="50"
        :width="X(freqs[5]) - X(-2) + 16"
        height="185"
        rx="6"
        class="fd"
        opacity="0.08"
      />
      <circle
        v-for="(u, i) in freqs"
        :key="i"
        :cx="X(u)"
        :cy="Y(model(0, u))"
        r="4"
        :class="heldTail(i) ? 'fbg d' : 'fink'"
        :stroke-width="heldTail(i) ? 2 : 0"
      />
      <path
        :d="`M${X(-2)},${Y(model(4, -2))} V${Y(model(0, -2))}`"
        class="d"
        stroke-width="2.4"
      />
      <text x="330" y="24" text-anchor="middle" font-weight="600">
        low-frequency tail held out (extrapolation)
      </text>
      <text x="330" y="40" text-anchor="middle" class="small">
        max |ΔZ| / |Z| ≈ 0.35 &gt; 0.20 → PredictionUnstable
      </text>
    </g>
    <text x="50" y="262" class="small">
      ● training (fitted) ○ held-out (never used for generation, fitting or
      selection) — lines: the five Top-5 models
    </text>
  </svg>
</template>
