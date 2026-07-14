<script setup lang="ts">
defineProps<{
  gap?: 'sm' | 'md' | 'lg'
}>()
</script>

<template>
  <div
    :class="{
      'flex flex-col gap-3': gap === 'sm',
      'flex flex-col gap-5': !gap || gap === 'md',
      'flex flex-col gap-6': gap === 'lg',
    }"
  >
    <slot />
  </div>
</template>
