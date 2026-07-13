<script setup lang="ts">
defineProps<{
  title?: string
  subtitle?: string
  padding?: boolean
}>()
</script>

<template>
  <section class="rounded-2xl border border-surface-200 bg-white shadow-(--shadow-app)">
    <header v-if="title || $slots.header" class="flex items-start justify-between gap-4 border-b border-surface-100 px-5 py-4">
      <div>
        <h3 v-if="title" class="text-base font-semibold text-surface-900">{{ title }}</h3>
        <p v-if="subtitle" class="mt-0.5 text-sm text-surface-500">{{ subtitle }}</p>
        <slot name="header" />
      </div>
      <div v-if="$slots.actions">
        <slot name="actions" />
      </div>
    </header>
    <div :class="padding === false ? '' : 'p-5'">
      <slot />
    </div>
  </section>
</template>
