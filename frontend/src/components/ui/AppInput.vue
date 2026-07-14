<script setup lang="ts">
defineProps<{
  modelValue?: string
  label?: string
  placeholder?: string
  type?: string
  error?: string
  disabled?: boolean
  hint?: string
}>()

defineEmits<{
  'update:modelValue': [value: string]
}>()
</script>

<template>
  <div class="flex w-full flex-col gap-2">
    <label v-if="label" class="text-sm font-medium leading-none text-surface-700">
      {{ label }}
    </label>
    <input
      :value="modelValue"
      :type="type || 'text'"
      :placeholder="placeholder"
      :disabled="disabled"
      class="box-border h-10 w-full rounded-xl border border-surface-200 bg-white px-3.5 text-sm leading-none text-surface-900 shadow-sm outline-none transition placeholder:text-surface-400 focus:border-brand-500 focus:ring-4 focus:ring-brand-100 disabled:cursor-not-allowed disabled:bg-surface-100 disabled:text-surface-500"
      @input="$emit('update:modelValue', ($event.target as HTMLInputElement).value)"
    />
    <p v-if="error" class="text-xs leading-snug text-red-600">{{ error }}</p>
    <p v-else-if="hint" class="text-xs leading-snug text-surface-500">{{ hint }}</p>
  </div>
</template>
