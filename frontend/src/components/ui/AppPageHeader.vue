<script setup lang="ts">
defineProps<{
  title: string
  description?: string
  breadcrumbs?: { label: string; to?: string }[]
}>()
</script>

<template>
  <div class="mb-6 flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
    <div class="min-w-0">
      <nav v-if="breadcrumbs?.length" class="mb-2 flex flex-wrap items-center gap-2 text-xs text-surface-500">
        <template v-for="(crumb, index) in breadcrumbs" :key="`${crumb.label}-${index}`">
          <RouterLink v-if="crumb.to" :to="crumb.to" class="hover:text-surface-800">{{ crumb.label }}</RouterLink>
          <span v-else>{{ crumb.label }}</span>
          <span v-if="index < breadcrumbs.length - 1" class="text-surface-300">/</span>
        </template>
      </nav>
      <h1 class="text-2xl font-semibold tracking-tight text-surface-900">{{ title }}</h1>
      <p v-if="description" class="mt-1 max-w-2xl text-sm text-surface-500">{{ description }}</p>
    </div>
    <div v-if="$slots.actions" class="flex shrink-0 flex-wrap items-center gap-2">
      <slot name="actions" />
    </div>
  </div>
</template>
