<script setup lang="ts" generic="T extends object">
import { ref } from 'vue'
import AppButton from '@/components/ui/AppButton.vue'
import AppModal from '@/components/ui/AppModal.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppTable from '@/components/ui/AppTable.vue'
import type { TableColumn } from '@/components/ui/table'
import { useResourceList } from '@/composables/useResourceList'
import type { Paginated } from '@/types'

const props = defineProps<{
  title: string
  description: string
  breadcrumbs: { label: string; to?: string }[]
  columns: TableColumn<T>[]
  loader: (search: string) => Promise<Paginated<T>>
  searchPlaceholder?: string
  actionLabel?: string
  createHint?: string
}>()

const createOpen = ref(false)
const { rows, loading, onSearch } = useResourceList(props.loader)
</script>

<template>
  <div>
    <AppPageHeader :title="title" :description="description" :breadcrumbs="breadcrumbs">
      <template v-if="actionLabel" #actions>
        <AppButton :label="actionLabel" icon="pi pi-plus" @click="createOpen = true" />
      </template>
    </AppPageHeader>

    <AppTable
      :columns="columns"
      :rows="rows"
      :loading="loading"
      :search-placeholder="searchPlaceholder || 'Search…'"
      @search="onSearch"
    />

    <AppModal
      v-if="actionLabel"
      :open="createOpen"
      :title="actionLabel"
      :description="createHint || 'Form is prepared for API wiring.'"
      @close="createOpen = false"
    >
      <p class="text-sm text-surface-500">
        Create/edit actions will be connected after DRF endpoints are available.
      </p>
      <template #footer>
        <AppButton label="Close" variant="secondary" @click="createOpen = false" />
      </template>
    </AppModal>
  </div>
</template>
