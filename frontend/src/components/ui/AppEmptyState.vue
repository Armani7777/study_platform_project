<script setup lang="ts">
import { useI18n } from 'vue-i18n'

withDefaults(
  defineProps<{
    title?: string
    description?: string
    icon?: string
  }>(),
  {},
)

const { t } = useI18n()
</script>

<template>
  <div class="flex flex-col items-center justify-center gap-3 px-6 py-16 text-center">
    <div class="flex h-12 w-12 items-center justify-center rounded-2xl bg-surface-100 text-surface-500">
      <i :class="icon || 'pi pi-inbox'" />
    </div>
    <div>
      <p class="text-sm font-medium text-surface-800">{{ title || t('common.nothingHere') }}</p>
      <p class="mt-1 max-w-sm text-sm text-surface-500">
        {{ description || t('common.nothingHereDesc') }}
      </p>
    </div>
    <div v-if="$slots.actions" class="mt-2">
      <slot name="actions" />
    </div>
  </div>
</template>
