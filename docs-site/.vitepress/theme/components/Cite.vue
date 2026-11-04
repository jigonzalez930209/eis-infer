<script setup lang="ts">
// Inline citation: "(Saccoccio et al., 2014)", from the paper's bibliography.
import { citationLabel, missing } from "../lab/refs";

const props = defineProps<{ k: string }>();
if (missing([props.k]).length) console.warn(`unknown citation key: ${props.k}`);
</script>

<template>
  <cite class="not-italic whitespace-nowrap text-[var(--vp-c-text-2)]">({{ citationLabel(props.k) }})</cite>
</template>
