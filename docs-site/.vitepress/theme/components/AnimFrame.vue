<script setup lang="ts">
// Frame of an animated figure: pauses off-screen, offers a replay (the slot
// is re-mounted, so every CSS animation restarts) and carries the caption.
import { nextTick, onBeforeUnmount, onMounted, ref, watch } from "vue";
import Icon from "./Icon.vue";

defineProps<{ caption?: string }>();
const root = ref<HTMLElement | null>(null);
const paused = ref(false);
const generation = ref(0);
let observer: IntersectionObserver | undefined;

const reduced = () =>
  typeof window !== "undefined" &&
  window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// SMIL motion (animate, animateMotion) ignores CSS play-state: pause the
// SVG timelines directly.
function syncTimelines() {
  root.value?.querySelectorAll("svg").forEach((svg) => {
    if (paused.value || reduced()) svg.pauseAnimations();
    else svg.unpauseAnimations();
  });
}

onMounted(() => {
  observer = new IntersectionObserver(([entry]) => {
    paused.value = !entry.isIntersecting;
  });
  if (root.value) observer.observe(root.value);
  syncTimelines();
});
watch(paused, syncTimelines);
watch(generation, () => nextTick(syncTimelines));
onBeforeUnmount(() => observer?.disconnect());
</script>

<template>
  <figure ref="root" class="not-prose my-6">
    <div
      class="anim relative overflow-hidden rounded-xl border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg-soft)] p-3"
      :class="{ paused }"
    >
      <div :key="generation" class="anim-body"><slot /></div>
      <button
        type="button"
        class="absolute right-2 top-2 inline-flex items-center gap-1 rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1 text-xs text-[var(--vp-c-text-2)] hover:text-[var(--vp-c-brand-1)]"
        aria-label="Replay animation"
        @click="generation++"
      >
        <Icon name="repro" :size="14" /> replay
      </button>
    </div>
    <figcaption v-if="caption" class="anim-caption">{{ caption }}</figcaption>
  </figure>
</template>
