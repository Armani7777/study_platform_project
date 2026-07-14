<script setup lang="ts">
import { useI18n } from 'vue-i18n'

export interface SelectOption {
  value: string | number
  label: string
}

defineProps<{
  modelValue?: string | number | null
  label?: string
  options: SelectOption[]
  placeholder?: string
  error?: string
  disabled?: boolean
  hint?: string
}>()

defineEmits<{
  'update:modelValue': [value: string]
}>()

const { t } = useI18n()
</script>

<template>
  <div class="flex w-full flex-col gap-2">
    <label v-if="label" class="text-sm font-medium leading-none text-surface-700">
      {{ label }}
    </label>
    <div class="relative">
      <select
        :value="modelValue ?? ''"
        :disabled="disabled"
        class="box-border h-10 w-full appearance-none rounded-xl border border-surface-200 bg-white py-0 pr-10 pl-3.5 text-sm leading-none text-surface-900 shadow-sm outline-none transition focus:border-brand-500 focus:ring-4 focus:ring-brand-100 disabled:cursor-not-allowed disabled:bg-surface-100 disabled:text-surface-500"
        @change="$emit('update:modelValue', ($event.target as HTMLSelectElement).value)"
      >
        <option disabled value="">{{ placeholder || t('common.select') }}</option>
        <option v-for="option in options" :key="option.value" :value="option.value">
          {{ option.label }}
        </option>
      </select>
      <i
        class="pi pi-chevron-down pointer-events-none absolute top-1/2 right-3.5 -translate-y-1/2 text-[10px] text-surface-400"
        aria-hidden="true"
      />
    </div>
    <p v-if="error" class="text-xs leading-snug text-red-600">{{ error }}</p>
    <p v-else-if="hint" class="text-xs leading-snug text-surface-500">{{ hint }}</p>
  </div>
</template>
