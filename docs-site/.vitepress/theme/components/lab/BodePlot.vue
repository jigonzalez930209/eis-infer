<script setup lang="ts">
// Bode plot with two vertical axes: |Z| (log, left, solid marks) and the
// phase in degrees (linear, right, hollow marks), against log frequency.
import { computed, ref } from "vue";
import type { Impedance } from "../../lab/engine";
import { ticks, fmt } from "../../lab/axes";

export interface BodeCurve {
  name: string;
  color: string;
  points: Impedance[];
  /** Model curve: joined by a line. Measurements: marks only. */
  line?: boolean;
}

const props = defineProps<{ curves: BodeCurve[]; label: string }>();

const W = 760;
const H = 380;
const pad = { l: 72, r: 72, t: 16, b: 50 };

interface Row {
  f: number;
  mag: number;
  phase: number;
}
const rows = computed(() =>
  props.curves.map((c) => ({
    ...c,
    rows: c.points
      .filter((p) => p.frequency_hz > 0 && Number.isFinite(p.z_re) && Number.isFinite(p.z_im))
      .map((p) => ({
        f: Math.log10(p.frequency_hz),
        mag: Math.hypot(p.z_re, p.z_im),
        phase: (Math.atan2(p.z_im, p.z_re) * 180) / Math.PI,
      }))
      .filter((r) => r.mag > 0) as Row[],
  })),
);

const bounds = computed(() => {
  const all = rows.value.flatMap((c) => c.rows);
  if (!all.length) return null;
  const span = (get: (r: Row) => number, zeroIn = false) => {
    let a = Math.min(...all.map(get));
    let b = Math.max(...all.map(get));
    if (zeroIn) {
      a = Math.min(a, 0);
      b = Math.max(b, 0);
    }
    const d = b - a || Math.abs(a) || 1;
    return [a - d * 0.06, b + d * 0.06];
  };
  const [fx0, fx1] = span((r) => r.f);
  const [mx0, mx1] = span((r) => Math.log10(r.mag));
  const [px0, px1] = span((r) => r.phase, true);
  return { fx0, fx1, mx0, mx1, px0, px1 };
});

const sx = (f: number) => {
  const b = bounds.value!;
  return pad.l + ((f - b.fx0) / (b.fx1 - b.fx0)) * (W - pad.l - pad.r);
};
const sMag = (m: number) => {
  const b = bounds.value!;
  return pad.t + (1 - (Math.log10(m) - b.mx0) / (b.mx1 - b.mx0)) * (H - pad.t - pad.b);
};
const sPhase = (p: number) => {
  const b = bounds.value!;
  return pad.t + (1 - (p - b.px0) / (b.px1 - b.px0)) * (H - pad.t - pad.b);
};

const xTicks = computed(() => (bounds.value ? ticks(bounds.value.fx0, bounds.value.fx1, true) : []));
const magTicks = computed(() => (bounds.value ? ticks(bounds.value.mx0, bounds.value.mx1, true) : []));
const phaseTicks = computed(() => (bounds.value ? ticks(bounds.value.px0, bounds.value.px1, false) : []));

const paths = computed(() =>
  rows.value.map((c) => ({
    ...c,
    magD: c.rows.length
      ? "M" + c.rows.map((r) => `${sx(r.f).toFixed(1)},${sMag(r.mag).toFixed(1)}`).join(" L")
      : "",
    phaseD: c.rows.length
      ? "M" + c.rows.map((r) => `${sx(r.f).toFixed(1)},${sPhase(r.phase).toFixed(1)}`).join(" L")
      : "",
  })),
);

// Read-out: the nearest drawn mark, on either axis, to the pointer.
const hover = ref<{ text: string; px: number; py: number } | null>(null);
function onMove(event: PointerEvent) {
  if (!bounds.value) return;
  const box = (event.currentTarget as SVGSVGElement).getBoundingClientRect();
  const mx = ((event.clientX - box.left) / box.width) * W;
  const my = ((event.clientY - box.top) / box.height) * H;
  let best: { d: number; text: string; px: number; py: number } | null = null;
  for (const c of rows.value) {
    for (const r of c.rows) {
      const fx = sx(r.f);
      for (const [py, text] of [
        [sMag(r.mag), `${c.name} |Z| = ${fmt(r.mag)} Ω`],
        [sPhase(r.phase), `${c.name} φ = ${r.phase.toFixed(1)}°`],
      ] as const) {
        const d = (fx - mx) ** 2 + (py - my) ** 2;
        if (!best || d < best.d) best = { d, text: `${text} at ${fmt(10 ** r.f)} Hz`, px: fx, py };
      }
    }
  }
  hover.value = best && best.d < 28 ** 2 ? { text: best.text, px: best.px, py: best.py } : null;
}
</script>

<template>
  <figure class="not-prose my-2">
    <svg
      :viewBox="`0 0 ${W} ${H}`"
      role="img"
      :aria-label="label"
      class="w-full select-none"
      @pointermove="onMove"
      @pointerleave="hover = null"
    >
      <g v-if="bounds">
        <g class="lab-grid">
          <line v-for="v in xTicks" :key="'gx' + v" :x1="sx(Math.log10(v))" :x2="sx(Math.log10(v))" :y1="pad.t" :y2="H - pad.b" />
          <line v-for="v in magTicks" :key="'gm' + v" :x1="pad.l" :x2="W - pad.r" :y1="sMag(v)" :y2="sMag(v)" />
        </g>
        <rect :x="pad.l" :y="pad.t" :width="W - pad.l - pad.r" :height="H - pad.t - pad.b" fill="none" class="lab-frame" />

        <g class="lab-ticks">
          <text v-for="v in xTicks" :key="'tx' + v" :x="sx(Math.log10(v))" :y="H - pad.b + 16" text-anchor="middle">{{ fmt(v) }}</text>
          <text v-for="v in magTicks" :key="'tm' + v" :x="pad.l - 8" :y="sMag(v) + 4" text-anchor="end">{{ fmt(v) }}</text>
          <text v-for="v in phaseTicks" :key="'tp' + v" :x="W - pad.r + 8" :y="sPhase(v) + 4" text-anchor="start">{{ fmt(v) }}</text>
        </g>

        <text :x="(pad.l + W - pad.r) / 2" :y="H - 10" text-anchor="middle" class="lab-axis">frequency (Hz)</text>
        <text :x="16" :y="(pad.t + H - pad.b) / 2" text-anchor="middle" class="lab-axis" :transform="`rotate(-90 16 ${(pad.t + H - pad.b) / 2})`">|Z| (Ω)</text>
        <text :x="W - 14" :y="(pad.t + H - pad.b) / 2" text-anchor="middle" class="lab-axis" :transform="`rotate(90 ${W - 14} ${(pad.t + H - pad.b) / 2})`">phase (°)</text>

        <g v-for="c in paths" :key="c.name">
          <path v-if="c.line && c.magD" :d="c.magD" class="lab-line" :style="{ stroke: c.color }" />
          <path v-if="c.line && c.phaseD" :d="c.phaseD" class="lab-line dashed" :style="{ stroke: c.color }" />
          <template v-if="!c.line">
            <circle v-for="(r, i) in c.rows" :key="'m' + i" :cx="sx(r.f)" :cy="sMag(r.mag)" r="3.4" class="lab-dot" :style="{ fill: c.color }" />
            <circle v-for="(r, i) in c.rows" :key="'p' + i" :cx="sx(r.f)" :cy="sPhase(r.phase)" r="3.2" class="lab-hollow" :style="{ stroke: c.color }" />
          </template>
        </g>

        <circle v-if="hover" :cx="hover.px" :cy="hover.py" r="6" class="lab-hover" />
      </g>
      <text v-else :x="W / 2" :y="H / 2" text-anchor="middle" class="lab-axis">no data</text>
    </svg>
    <figcaption class="flex flex-wrap items-center gap-x-4 gap-y-1 px-1 pt-1 text-xs text-[var(--vp-c-text-2)]">
      <span v-for="c in curves" :key="c.name" class="inline-flex items-center gap-1.5">
        <svg width="18" height="8" aria-hidden="true">
          <line x1="0" x2="18" y1="4" y2="4" :style="{ stroke: c.color }" :stroke-width="c.line ? 2 : 0" />
          <circle v-if="!c.line" cx="9" cy="4" r="3.4" :style="{ fill: c.color }" />
        </svg>
        {{ c.name }}
      </span>
      <span class="ml-auto">solid marks: |Z| (left) · hollow marks: phase (right)</span>
      <span v-if="hover" class="font-mono">{{ hover.text }}</span>
    </figcaption>
  </figure>
</template>

<style scoped>
.lab-grid line {
  stroke: var(--vp-c-divider);
  stroke-width: 1;
  opacity: 0.6;
}
.lab-frame {
  stroke: var(--vp-c-divider);
}
.lab-ticks text {
  fill: var(--vp-c-text-2);
  font-size: 11px;
  font-family: var(--vp-font-family-mono);
}
.lab-axis {
  fill: var(--vp-c-text-1);
  font-size: 12px;
  font-weight: 600;
}
.lab-line {
  fill: none;
  stroke-width: 2.2;
  stroke-linejoin: round;
  stroke-linecap: round;
}
.lab-line.dashed {
  stroke-dasharray: 5 4;
}
.lab-dot {
  stroke: var(--vp-c-bg);
  stroke-width: 1;
}
.lab-hollow {
  fill: var(--vp-c-bg);
  stroke-width: 1.6;
}
.lab-hover {
  fill: none;
  stroke: var(--vp-c-text-1);
  stroke-width: 1.5;
}
</style>
