<script setup lang="ts">
import { withBase } from "vitepress";
import Icon from "./Icon.vue";

defineProps<{ title: string; icon: string; link?: string }>();
</script>

<template>
  <component
    :is="link ? 'a' : 'div'"
    :href="link ? withBase(link) : undefined"
    class="group block rounded-xl border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg-soft)] p-5 !no-underline transition hover:border-[var(--vp-c-brand-1)] hover:shadow-md"
  >
    <div
      class="mb-3 inline-flex h-10 w-10 items-center justify-center rounded-lg bg-[var(--vp-c-brand-soft)] text-[var(--vp-c-brand-1)]"
    >
      <Icon :name="icon" :size="22" />
    </div>
    <div class="mb-1 font-semibold text-[var(--vp-c-text-1)]">{{ title }}</div>
    <div class="text-sm leading-relaxed text-[var(--vp-c-text-2)]">
      <slot />
    </div>
  </component>
</template>
