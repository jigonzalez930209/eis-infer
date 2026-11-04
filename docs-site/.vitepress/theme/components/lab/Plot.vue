<script setup lang="ts">
// One plot for the playground: Nyquist (equal axes) or Bode (log axes), any
// number of series, a read-out of the nearest point under the pointer.
// Pure SVG, no chart library: the marks are the data, nothing decorative.
import { computed, ref } from "vue";
import { ticks, fmt } from "../../lab/axes";

export interface PlotPoint {
  x: number;
  y: number;
}
export interface PlotSeries {
  name: string;
  color: string;
  points: PlotPoint[];
  /** Joined by a line (model curves); otherwise drawn as dots (measurements). */
  line?: boolean;
  dashed?: boolean;
}

const props = withDefaults(
  defineProps<{
    series: PlotSeries[];
    xLabel: string;
    yLabel: string;
    xLog?: boolean;
    yLog?: boolean;
    /** Same scale on both axes (Nyquist). */
    equal?: boolean;
    label: string;
  }>(),
  { xLog: false, yLog: false, equal: false },
);

const W = 560;
const H = 330;
const pad = { l: 64, r: 18, t: 14, b: 46 };

const valid = (v: number, log: boolean) =>
  Number.isFinite(v) && (!log || v > 0);
const tr = (v: number, log: boolean) => (log ? Math.log10(v) : v);

const extent = computed(() => {
  let x0 = Infinity;
  let x1 = -Infinity;
  let y0 = Infinity;
  let y1 = -Infinity;
  for (const s of props.series) {
    for (const p of s.points) {
      if (!valid(p.x, props.xLog) || !valid(p.y, props.yLog)) continue;
      const x = tr(p.x, props.xLog);
      const y = tr(p.y, props.yLog);
      x0 = Math.min(x0, x);
      x1 = Math.max(x1, x);
      y0 = Math.min(y0, y);
      y1 = Math.max(y1, y);
    }
  }
  if (!Number.isFinite(x0)) return null;
  const pad2 = (a: number, b: number) => {
    const span = b - a || Math.abs(a) || 1;
    return [a - span * 0.05, b + span * 0.05];
  };
  let [ex0, ex1] = pad2(x0, x1);
  let [ey0, ey1] = pad2(y0, y1);
  if (props.equal) {
    // Equal scale: both axes share the larger span, centred on the data.
    const span = Math.max(ex1 - ex0, ey1 - ey0);
    const cx = (ex0 + ex1) / 2;
    const cy = (ey0 + ey1) / 2;
    [ex0, ex1] = [cx - span / 2, cx + span / 2];
    [ey0, ey1] = [cy - span / 2, cy + span / 2];
  }
  return { x0: ex0, x1: ex1, y0: ey0, y1: ey1 };
});

const sx = (v: number) => {
  const e = extent.value!;
  return pad.l + ((tr(v, props.xLog) - e.x0) / (e.x1 - e.x0)) * (W - pad.l - pad.r);
};
const sy = (v: number) => {
  const e = extent.value!;
  return H - pad.b - ((tr(v, props.yLog) - e.y0) / (e.y1 - e.y0)) * (H - pad.t - pad.b);
};

const xTicks = computed(() =>
  extent.value ? ticks(extent.value.x0, extent.value.x1, props.xLog) : [],
);
const yTicks = computed(() =>
  extent.value ? ticks(extent.value.y0, extent.value.y1, props.yLog) : [],
);

const paths = computed(() =>
  props.series.map((s) => {
    const pts = s.points.filter((p) => valid(p.x, props.xLog) && valid(p.y, props.yLog));
    const d = pts.length
      ? "M" + pts.map((p) => `${sx(p.x).toFixed(1)},${sy(p.y).toFixed(1)}`).join(" L")
      : "";
    return { ...s, d, drawn: pts };
  }),
);

// Read-out: the nearest drawn point to the pointer, in pixels.
const hover = ref<{ x: number; y: number; series: string; px: number; py: number } | null>(null);
function onMove(event: PointerEvent) {
  const svg = event.currentTarget as SVGSVGElement;
  const box = svg.getBoundingClientRect();
  const mx = ((event.clientX - box.left) / box.width) * W;
  const my = ((event.clientY - box.top) / box.height) * H;
  let best: { d: number; hit: { x: number; y: number; series: string; px: number; py: number } } | null = null;
  for (const s of paths.value) {
    for (const p of s.drawn) {
      const px = sx(p.x);
      const py = sy(p.y);
      const d = (px - mx) ** 2 + (py - my) ** 2;
      if (!best || d < best.d) best = { d, hit: { x: p.x, y: p.y, series: s.name, px, py } };
    }
  }
  hover.value = best && best.d < 30 ** 2 ? best.hit : null;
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
      <g v-if="extent">
        <g class="lab-grid">
          <line
            v-for="v in xTicks"
            :key="'gx' + v"
            :x1="sx(v)" :x2="sx(v)"
            :y1="pad.t" :y2="H - pad.b"
          />
          <line
            v-for="v in yTicks"
            :key="'gy' + v"
            :x1="pad.l" :x2="W - pad.r"
            :y1="sy(v)" :y2="sy(v)"
          />
        </g>
        <rect
          :x="pad.l" :y="pad.t"
          :width="W - pad.l - pad.r" :height="H - pad.t - pad.b"
          fill="none" class="lab-frame"
        />
        <g class="lab-ticks">
          <template v-for="v in xTicks" :key="'tx' + v">
            <text :x="sx(v)" :y="H - pad.b + 16" text-anchor="middle">{{ fmt(v) }}</text>
          </template>
          <template v-for="v in yTicks" :key="'ty' + v">
            <text :x="pad.l - 8" :y="sy(v) + 4" text-anchor="end">{{ fmt(v) }}</text>
          </template>
        </g>
        <text
          :x="(pad.l + W - pad.r) / 2" :y="H - 8"
          text-anchor="middle" class="lab-axis"
        >{{ xLabel }}</text>
        <text
          :x="14" :y="(pad.t + H - pad.b) / 2"
          text-anchor="middle" class="lab-axis"
          :transform="`rotate(-90 14 ${(pad.t + H - pad.b) / 2})`"
        >{{ yLabel }}</text>

        <g v-for="s in paths" :key="s.name">
          <path
            v-if="s.line && s.d"
            :d="s.d"
            class="lab-line"
            :class="{ dashed: s.dashed }"
            :style="{ stroke: s.color }"
          />
          <template v-else>
            <circle
              v-for="(p, i) in s.drawn"
              :key="i"
              :cx="sx(p.x)" :cy="sy(p.y)" r="3.4"
              class="lab-dot"
              :style="{ fill: s.color }"
            />
          </template>
        </g>

        <g v-if="hover">
          <circle :cx="hover.px" :cy="hover.py" r="6" class="lab-hover" />
        </g>
      </g>
      <text v-else :x="W / 2" :y="H / 2" text-anchor="middle" class="lab-axis">
        no data
      </text>
    </svg>
    <figcaption class="flex flex-wrap items-center gap-x-4 gap-y-1 px-1 pt-1 text-xs text-[var(--vp-c-text-2)]">
      <span v-for="s in series" :key="s.name" class="inline-flex items-center gap-1.5">
        <svg width="18" height="8" aria-hidden="true">
          <line
            x1="0" x2="18" y1="4" y2="4"
            :style="{ stroke: s.color }"
            :stroke-width="s.line ? 2 : 0"
            :stroke-dasharray="s.dashed ? '4 3' : undefined"
          />
          <circle v-if="!s.line" cx="9" cy="4" r="3.4" :style="{ fill: s.color }" />
        </svg>
        {{ s.name }}
      </span>
      <span v-if="hover" class="ml-auto font-mono">
        {{ hover.series }}: {{ fmt(hover.x) }}, {{ fmt(hover.y) }}
      </span>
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
.lab-hover {
  fill: none;
  stroke: var(--vp-c-text-1);
  stroke-width: 1.5;
}
</style>
