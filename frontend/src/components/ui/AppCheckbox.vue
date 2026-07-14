<script setup lang="ts">
defineProps<{
  modelValue?: boolean
  label: string
  disabled?: boolean
}>()

defineEmits<{
  'update:modelValue': [value: boolean]
}>()
</script>

<template>
  <label
    class="flex cursor-pointer items-start gap-3 rounded-xl border border-surface-200 bg-surface-50 px-3.5 py-3 text-sm leading-snug text-surface-700 transition hover:bg-surface-100/80"
    :class="{ 'cursor-not-allowed opacity-60': disabled }"
  >
    <input
      type="checkbox"
      class="mt-0.5 h-4 w-4 shrink-0 rounded border-surface-300 text-brand-600 focus:ring-brand-500"
      :checked="modelValue"
      :disabled="disabled"
      @change="$emit('update:modelValue', ($event.target as HTMLInputElement).checked)"
    />
    <span>{{ label }}</span>
  </label>
</template>
