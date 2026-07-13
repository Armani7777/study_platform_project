<script setup lang="ts">
defineProps<{
  title?: string
  description?: string
  icon?: string
}>()
</script>

<template>
  <div class="flex flex-col items-center justify-center gap-3 px-6 py-16 text-center">
    <div class="flex h-12 w-12 items-center justify-center rounded-2xl bg-surface-100 text-surface-500">
      <i :class="icon || 'pi pi-inbox'" />
    </div>
    <div>
      <p class="text-sm font-medium text-surface-800">{{ title || 'Nothing here yet' }}</p>
      <p class="mt-1 max-w-sm text-sm text-surface-500">
        {{ description || 'When records appear, they will show up in this list.' }}
      </p>
    </div>
    <div v-if="$slots.actions" class="mt-2">
      <slot name="actions" />
    </div>
  </div>
</template>
