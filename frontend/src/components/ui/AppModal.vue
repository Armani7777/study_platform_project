<script setup lang="ts">
import { ref, watch } from 'vue'

const props = defineProps<{
  open: boolean
  title: string
  description?: string
  width?: string
}>()

defineEmits<{
  close: []
}>()

const offset = ref({ x: 0, y: 0 })
const dragging = ref(false)

let dragOrigin = { pointerX: 0, pointerY: 0, offsetX: 0, offsetY: 0 }

watch(
  () => props.open,
  (isOpen) => {
    if (isOpen) {
      offset.value = { x: 0, y: 0 }
    }
  },
)

function onDragStart(event: PointerEvent) {
  if (event.button !== 0) return
  dragging.value = true
  dragOrigin = {
    pointerX: event.clientX,
    pointerY: event.clientY,
    offsetX: offset.value.x,
    offsetY: offset.value.y,
  }
  window.addEventListener('pointermove', onDragMove)
  window.addEventListener('pointerup', onDragEnd)
}

function onDragMove(event: PointerEvent) {
  if (!dragging.value) return
  offset.value = {
    x: dragOrigin.offsetX + event.clientX - dragOrigin.pointerX,
    y: dragOrigin.offsetY + event.clientY - dragOrigin.pointerY,
  }
}

function onDragEnd() {
  dragging.value = false
  window.removeEventListener('pointermove', onDragMove)
  window.removeEventListener('pointerup', onDragEnd)
}
</script>

<template>
  <Teleport to="body">
    <div v-if="open" class="fixed inset-0 z-50 flex items-center justify-center p-4">
      <button
        type="button"
        class="absolute inset-0 bg-surface-950/40"
        aria-label="Close dialog"
        @click="$emit('close')"
      />
      <div
        class="relative w-full rounded-2xl border border-surface-200 bg-white shadow-xl"
        :style="{
          maxWidth: width || '32rem',
          transform: `translate(${offset.x}px, ${offset.y}px)`,
        }"
      >
        <header
          class="flex cursor-move items-start justify-between gap-4 border-b border-surface-100 px-5 py-4 select-none"
          @pointerdown="onDragStart"
        >
          <div>
            <h2 class="text-lg font-semibold text-surface-900">{{ title }}</h2>
            <p v-if="description" class="mt-1 text-sm text-surface-500">{{ description }}</p>
          </div>
          <button
            type="button"
            class="cursor-pointer rounded-lg p-2 text-surface-500 hover:bg-surface-100"
            @pointerdown.stop
            @click="$emit('close')"
          >
            <i class="pi pi-times" />
          </button>
        </header>
        <div class="px-5 py-5 sm:px-6">
          <slot />
        </div>
        <footer v-if="$slots.footer" class="flex justify-end gap-2 border-t border-surface-100 px-5 py-4">
          <slot name="footer" />
        </footer>
      </div>
    </div>
  </Teleport>
</template>
