<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import AppButton from '@/components/ui/AppButton.vue'
import AppModal from '@/components/ui/AppModal.vue'

defineProps<{
  open: boolean
  title?: string
  message?: string
  confirmLabel?: string
  loading?: boolean
}>()

defineEmits<{
  close: []
  confirm: []
}>()

const { t } = useI18n()
</script>

<template>
  <AppModal
    :open="open"
    :title="title || t('common.confirmAction')"
    :description="message || t('common.confirmUndo')"
    width="28rem"
    @close="$emit('close')"
  >
    <slot />
    <template #footer>
      <AppButton :label="t('common.cancel')" variant="secondary" @click="$emit('close')" />
      <AppButton
        :label="confirmLabel || t('common.confirm')"
        variant="danger"
        :loading="loading"
        @click="$emit('confirm')"
      />
    </template>
  </AppModal>
</template>
