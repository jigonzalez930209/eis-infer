<script setup lang="ts">
withDefaults(defineProps<{ cols?: 2 | 3 }>(), { cols: 3 });
</script>

<template>
  <div
    class="not-prose my-6 grid gap-4"
    :class="cols === 2 ? 'sm:grid-cols-2' : 'sm:grid-cols-2 lg:grid-cols-3'"
  >
    <slot />
  </div>
</template>
