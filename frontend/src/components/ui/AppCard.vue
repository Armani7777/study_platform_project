<script setup lang="ts">
withDefaults(
  defineProps<{
    title?: string
    subtitle?: string
    padding?: boolean
    flush?: boolean
  }>(),
  {
    padding: true,
    flush: false,
  },
)
</script>

<template>
  <section class="overflow-hidden rounded-2xl border border-surface-200 bg-white shadow-(--shadow-app)">
    <header
      v-if="title || $slots.header"
      class="flex items-start justify-between gap-4 border-b border-surface-100 px-5 py-4"
    >
      <div class="min-w-0">
        <h3 v-if="title" class="text-base font-semibold text-surface-900">{{ title }}</h3>
        <p v-if="subtitle" class="mt-1 text-sm leading-relaxed text-surface-500">{{ subtitle }}</p>
        <slot name="header" />
      </div>
      <div v-if="$slots.actions" class="shrink-0">
        <slot name="actions" />
      </div>
    </header>
    <div :class="flush || padding === false ? '' : 'p-5 sm:p-6'">
      <slot />
    </div>
  </section>
</template>
