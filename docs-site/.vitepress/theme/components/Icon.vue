<script setup lang="ts">
import { computed } from "vue";
import { icons } from "../icons.mjs";

const props = withDefaults(
  defineProps<{ name: string; size?: number | string }>(),
  { size: 20 },
);
const body = computed(() => {
  const value = (icons as Record<string, string>)[props.name];
  if (!value) throw new Error(`unknown icon '${props.name}'`);
  return value;
});
</script>

<template>
  <svg
    class="inline-block shrink-0 align-[-0.2em]"
    :width="size"
    :height="size"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.75"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
    v-html="body"
  />
</template>
