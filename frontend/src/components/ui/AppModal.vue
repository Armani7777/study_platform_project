<script setup lang="ts">
defineProps<{
  open: boolean
  title: string
  description?: string
  width?: string
}>()

defineEmits<{
  close: []
}>()
</script>

<template>
  <Teleport to="body">
    <div v-if="open" class="fixed inset-0 z-50 flex items-center justify-center p-4">
      <button
        type="button"
        class="absolute inset-0 bg-surface-950/40 backdrop-blur-[2px]"
        aria-label="Close dialog"
        @click="$emit('close')"
      />
      <div
        class="relative w-full rounded-2xl border border-surface-200 bg-white shadow-xl"
        :style="{ maxWidth: width || '32rem' }"
      >
        <header class="flex items-start justify-between gap-4 border-b border-surface-100 px-5 py-4">
          <div>
            <h2 class="text-lg font-semibold text-surface-900">{{ title }}</h2>
            <p v-if="description" class="mt-1 text-sm text-surface-500">{{ description }}</p>
          </div>
          <button
            type="button"
            class="rounded-lg p-2 text-surface-500 hover:bg-surface-100"
            @click="$emit('close')"
          >
            <i class="pi pi-times" />
          </button>
        </header>
        <div class="px-5 py-4">
          <slot />
        </div>
        <footer v-if="$slots.footer" class="flex justify-end gap-2 border-t border-surface-100 px-5 py-4">
          <slot name="footer" />
        </footer>
      </div>
    </div>
  </Teleport>
</template>
