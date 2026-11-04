<script setup lang="ts">
// A file stored with capacitive arcs at Z'' > 0 is detected and flipped on
// import; an outlier is reported by index and kept; the quality checks run on
// the full spectrum and end in `usable_for_fitting`.
const cycle = 11;
const at = (t: number) => (t / cycle).toFixed(3);
const show = (t: number) => ({
  values: "0;0;1;1",
  keyTimes: `0;${at(t)};${at(t + 0.3)};1`,
});

const points = Array.from({ length: 15 }, (_, i) => {
  const a = (Math.PI * (i + 0.5)) / 15;
  return { x: 190 - 125 * Math.cos(a), y: 105 * Math.sin(a) };
});
const outlier = 9;
const checks = [
  ["≥ 10 points", 4.2],
  ["≥ 3 points per decade", 4.9],
  ["span ≥ 1 decade", 5.6],
  ["duplicates resolved", 6.3],
  ["outliers flagged, kept", 7.0],
  ["score ≥ 0.50", 7.7],
] as const;
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Ingestion and quality control"
  >
    <!-- axes -->
    <line x1="40" y1="150" x2="340" y2="150" class="muted" />
    <line x1="50" y1="20" x2="50" y2="262" class="muted" />
    <text x="336" y="166" text-anchor="end" class="small">Z′</text>
    <text x="56" y="30" class="small">−Z″</text>

    <g transform="translate(0 150)">
      <g>
        <animateTransform
          attributeName="transform"
          type="scale"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          values="1 1;1 1;1 -1;1 -1"
          :keyTimes="`0;${at(1.6)};${at(2.6)};1`"
        />
        <circle
          v-for="(p, i) in points"
          :key="i"
          :cx="p.x"
          :cy="i === outlier ? p.y + 26 : p.y"
          r="4.2"
          class="fa"
        />
      </g>
      <circle
        :cx="points[outlier].x"
        :cy="-(points[outlier].y + 26)"
        r="10"
        class="d"
        stroke-width="2"
        opacity="0"
      >
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          v-bind="show(3.2)"
        />
      </circle>
    </g>

    <g opacity="1">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="1;1;0;0"
        :keyTimes="`0;${at(1.4)};${at(1.7)};1`"
      />
      <text x="190" y="252" text-anchor="middle" class="small">
        stored with Z″ &gt; 0 (capacitive positive)
      </text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(2.6)"
      />
      <text x="190" y="252" text-anchor="middle" class="small">
        convention detected → flipped, transformation recorded
      </text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(3.2)"
      />
      <text :x="points[outlier].x - 16"
        y="30"
        text-anchor="end"
        class="small">
        outlier #9: reported, kept
      </text>
    </g>

    <!-- checklist -->
    <text x="384" y="40" font-weight="600">quality on the full spectrum</text>
    <g v-for="([label, t], i) in checks" :key="label">
      <rect
        x="384"
        :y="58 + i * 28"
        width="16"
        height="16"
        rx="4"
        class="muted"
      />
      <path
        :d="`M387,${67 + i * 28} l4,4 l7,-8`"
        class="a"
        stroke-width="2.4"
        opacity="0"
      >
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          v-bind="show(t)"
        />
      </path>
      <text x="410" :y="71 + i * 28">{{ label }}</text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(8.5)"
      />
      <rect
        x="384"
        y="234"
        width="200"
        height="26"
        rx="13"
        class="fa"
        opacity="0.15"
      />
      <text x="484" y="251" text-anchor="middle" font-weight="600">
        usable_for_fitting = true
      </text>
    </g>
  </svg>
</template>
