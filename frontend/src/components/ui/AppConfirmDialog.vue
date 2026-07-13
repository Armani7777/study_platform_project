<script setup lang="ts">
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
</script>

<template>
  <AppModal
    :open="open"
    :title="title || 'Confirm action'"
    :description="message || 'This action cannot be undone.'"
    width="28rem"
    @close="$emit('close')"
  >
    <slot />
    <template #footer>
      <AppButton label="Cancel" variant="secondary" @click="$emit('close')" />
      <AppButton
        :label="confirmLabel || 'Confirm'"
        variant="danger"
        :loading="loading"
        @click="$emit('confirm')"
      />
    </template>
  </AppModal>
</template>
