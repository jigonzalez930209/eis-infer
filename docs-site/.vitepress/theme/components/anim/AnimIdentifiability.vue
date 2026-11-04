<script setup lang="ts">
// Profile-likelihood identifiability: the parameter is fixed at half and at
// twice its fitted value and the others are re-optimised (4 starts). It is
// identifiable when both refits exceed RSS + 3.84·σ² — the data determine it
// within a factor of two at the 95 % level. Left: a determined parameter.
// Right: a one-sided valley that the local standard error can miss.
const cycle = 10;
const at = (t: number) => (t / cycle).toFixed(3);
const W = 260;
const H = 150;
const top = 50;
const panel = (ox: number, f: (u: number) => number) =>
  "M" +
  Array.from({ length: 61 }, (_, i) => {
    const u = -1.5 + (3 * i) / 60; // log2 of the factor
    return `${(ox + ((u + 1.5) / 3) * W).toFixed(1)},${(top + H - f(u)).toFixed(1)}`;
  }).join(" L");
const good = (u: number) => Math.min(H - 6, 10 + 150 * u * u);
const flat = (u: number) =>
  Math.min(H - 6, u < 0 ? 10 + 160 * u * u : 10 + 6 * u * u);
const threshold = top + H - 60;
const xu = (ox: number, u: number) => ox + ((u + 1.5) / 3) * W;
const probes = [-1, 1];
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Profile-likelihood identifiability"
  >
    <g
      v-for="(spec, p) in [
        { ox: 40, f: good, ok: [true, true], label: 'determined' },
        { ox: 350, f: flat, ok: [true, false], label: 'one-sided valley' },
      ]"
      :key="p"
    >
      <text :x="spec.ox" y="30" font-weight="600">{{ spec.label }}</text>
      <line
        :x1="spec.ox"
        :y1="top + H"
        :x2="spec.ox + W"
        :y2="top + H"
        class="muted"
      />
      <line
        :x1="spec.ox"
        :y1="threshold"
        :x2="spec.ox + W"
        :y2="threshold"
        class="d"
        stroke-dasharray="5 4"
      />
      <text :x="spec.ox + W" :y="threshold - 5" text-anchor="end" class="small">
        RSS + 3.84 σ²
      </text>
      <path :d="panel(spec.ox, spec.f)" class="a" stroke-width="2.4" />
      <line
        :x1="xu(spec.ox, 0)"
        :y1="top + H"
        :x2="xu(spec.ox, 0)"
        :y2="top + H - 10"
        class="ink"
        stroke-width="2"
      />
      <text
        :x="xu(spec.ox, 0)"
        :y="top + H + 14"
        text-anchor="middle"
        class="small"
      >
        θ̂
      </text>
      <text
        :x="xu(spec.ox, -1)"
        :y="top + H + 14"
        text-anchor="middle"
        class="small"
      >
        θ̂ / 2
      </text>
      <text
        :x="xu(spec.ox, 1)"
        :y="top + H + 14"
        text-anchor="middle"
        class="small"
      >
        2 θ̂
      </text>

      <g v-for="(u, k) in probes" :key="k">
        <line
          :x1="xu(spec.ox, u)"
          :y1="top + H"
          :x2="xu(spec.ox, u)"
          :y2="top + H - spec.f(u)"
          class="b"
          stroke-width="2"
          stroke-dasharray="200"
          stroke-dashoffset="200"
        >
          <animate
            attributeName="stroke-dashoffset"
            :dur="`${cycle}s`"
            repeatCount="indefinite"
            values="200;200;0;0"
            :keyTimes="`0;${at(1 + k + p * 2.4)};${at(1.8 + k + p * 2.4)};1`"
          />
        </line>
        <g opacity="0">
          <animate
            attributeName="opacity"
            :dur="`${cycle}s`"
            repeatCount="indefinite"
            values="0;0;1;1"
            :keyTimes="`0;${at(1.8 + k + p * 2.4)};${at(2 + k + p * 2.4)};1`"
          />
          <circle
            :cx="xu(spec.ox, u)"
            :cy="top + H - spec.f(u)"
            r="5"
            :class="spec.ok[k] ? 'fa' : 'fd'"
          />
          <text
            :x="xu(spec.ox, u) + (u < 0 ? 8 : -8)"
            :y="top + H - spec.f(u) + (spec.f(u) > 80 ? 20 : -10)"
            :text-anchor="u < 0 ? 'start' : 'end'"
            class="small"
          >
            {{ spec.ok[k] ? "above" : "below" }}
          </text>
        </g>
      </g>
      <g opacity="0">
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          values="0;0;1;1"
          :keyTimes="`0;${at(3.2 + p * 2.4)};${at(3.5 + p * 2.4)};1`"
        />
        <text
          :x="spec.ox + W / 2"
          y="252"
          text-anchor="middle"
          font-weight="600"
          :style="`fill: var(${p === 0 ? '--anim-a' : '--anim-d'})`"
        >
          {{ p === 0 ? "✓ identifiable" : "✗ not identifiable" }}
        </text>
      </g>
    </g>
    <text x="320" y="268" text-anchor="middle" class="small">
      profile RSS(θ) with the other parameters re-optimised (4 starts per refit)
    </text>
  </svg>
</template>
