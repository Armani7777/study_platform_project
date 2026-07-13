<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(
  defineProps<{
    label?: string
    variant?: 'primary' | 'secondary' | 'ghost' | 'danger'
    size?: 'sm' | 'md'
    loading?: boolean
    disabled?: boolean
    type?: 'button' | 'submit' | 'reset'
    icon?: string
  }>(),
  {
    variant: 'primary',
    size: 'md',
    type: 'button',
  },
)

const classes = computed(() => {
  const base =
    'inline-flex items-center justify-center gap-2 rounded-xl font-medium transition-[background,box-shadow,transform] duration-150 disabled:cursor-not-allowed disabled:opacity-50'
  const sizes = props.size === 'sm' ? 'h-9 px-3 text-sm' : 'h-10 px-4 text-sm'
  const variants = {
    primary: 'bg-brand-600 text-white hover:bg-brand-700 shadow-sm',
    secondary: 'bg-white text-surface-800 border border-surface-200 hover:bg-surface-50',
    ghost: 'bg-transparent text-surface-700 hover:bg-surface-100',
    danger: 'bg-red-600 text-white hover:bg-red-700',
  } as const
  return `${base} ${sizes} ${variants[props.variant]}`
})
</script>

<template>
  <button :type="type" :class="classes" :disabled="disabled || loading">
    <i v-if="loading" class="pi pi-spin pi-spinner text-sm" />
    <i v-else-if="icon" :class="[icon, 'text-sm']" />
    <span v-if="label || $slots.default"><slot>{{ label }}</slot></span>
  </button>
</template>
