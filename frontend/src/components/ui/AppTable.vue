<script setup lang="ts" generic="T extends object">
import { computed, ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import AppButton from '@/components/ui/AppButton.vue'
import AppEmptyState from '@/components/ui/AppEmptyState.vue'
import AppInput from '@/components/ui/AppInput.vue'
import AppLoader from '@/components/ui/AppLoader.vue'
import type { TableColumn } from '@/components/ui/table'

const { t } = useI18n()

const props = withDefaults(
  defineProps<{
    columns: TableColumn<T>[]
    rows: T[]
    loading?: boolean
    searchPlaceholder?: string
    pageSize?: number
    emptyTitle?: string
    emptyDescription?: string
    embedded?: boolean
  }>(),
  {
    pageSize: 8,
    embedded: false,
  },
)

const emit = defineEmits<{
  search: [value: string]
}>()

const search = ref('')
const page = ref(1)
const sortKey = ref<string | null>(null)
const sortDir = ref<'asc' | 'desc'>('asc')

watch(search, (value) => {
  page.value = 1
  emit('search', value)
})

const sortedRows = computed(() => {
  const data = [...props.rows]
  if (!sortKey.value) return data
  const key = sortKey.value
  return data.sort((a, b) => {
    const av = String((a as Record<string, unknown>)[key] ?? '')
    const bv = String((b as Record<string, unknown>)[key] ?? '')
    const cmp = av.localeCompare(bv, undefined, { numeric: true, sensitivity: 'base' })
    return sortDir.value === 'asc' ? cmp : -cmp
  })
})

const totalPages = computed(() => Math.max(1, Math.ceil(sortedRows.value.length / props.pageSize)))

const pagedRows = computed(() => {
  const start = (page.value - 1) * props.pageSize
  return sortedRows.value.slice(start, start + props.pageSize)
})

function toggleSort(column: TableColumn<T>) {
  if (!column.sortable) return
  if (sortKey.value === column.key) {
    sortDir.value = sortDir.value === 'asc' ? 'desc' : 'asc'
  } else {
    sortKey.value = column.key
    sortDir.value = 'asc'
  }
}
</script>

<template>
  <div
    class="overflow-hidden bg-white"
    :class="embedded ? '' : 'rounded-2xl border border-surface-200 shadow-(--shadow-app)'"
  >
    <div class="flex flex-col gap-3 border-b border-surface-100 px-4 py-3.5 sm:flex-row sm:items-center sm:justify-between sm:px-5">
      <div class="w-full sm:max-w-sm">
        <AppInput v-model="search" :placeholder="searchPlaceholder || t('common.search')" />
      </div>
      <div v-if="$slots.toolbar" class="flex items-center gap-2">
        <slot name="toolbar" />
      </div>
    </div>

    <AppLoader v-if="loading" />

    <AppEmptyState
      v-else-if="!rows.length"
      :title="emptyTitle"
      :description="emptyDescription"
    />

    <div v-else class="overflow-x-auto">
      <table class="min-w-full text-left text-sm">
        <thead class="bg-surface-50 text-xs uppercase tracking-wide text-surface-500">
          <tr>
            <th
              v-for="column in columns"
              :key="column.key"
              class="px-4 py-3 font-medium"
              :class="column.class"
            >
              <button
                v-if="column.sortable"
                type="button"
                class="inline-flex items-center gap-1 hover:text-surface-800"
                @click="toggleSort(column)"
              >
                {{ column.label }}
                <i
                  v-if="sortKey === column.key"
                  :class="sortDir === 'asc' ? 'pi pi-sort-amount-up-alt' : 'pi pi-sort-amount-down'"
                  class="text-[10px]"
                />
              </button>
              <span v-else>{{ column.label }}</span>
            </th>
            <th v-if="$slots.actions" class="px-4 py-3" />
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="(row, index) in pagedRows"
            :key="index"
            class="border-t border-surface-100 hover:bg-surface-50/80"
          >
            <td
              v-for="column in columns"
              :key="column.key"
              class="px-4 py-3 text-surface-800"
              :class="column.class"
            >
              <slot :name="`cell-${column.key}`" :row="row">
                {{ (row as Record<string, unknown>)[column.key] }}
              </slot>
            </td>
            <td v-if="$slots.actions" class="px-4 py-3 text-right">
              <slot name="actions" :row="row" />
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div
      v-if="!loading && rows.length"
      class="flex items-center justify-between border-t border-surface-100 px-4 py-3.5 text-sm text-surface-500 sm:px-5"
    >
      <span>{{ t('common.results', { count: sortedRows.length }) }}</span>
      <div class="flex items-center gap-2">
        <AppButton
          :label="t('common.prev')"
          variant="secondary"
          size="sm"
          :disabled="page <= 1"
          @click="page -= 1"
        />
        <span>{{ page }} / {{ totalPages }}</span>
        <AppButton
          :label="t('common.next')"
          variant="secondary"
          size="sm"
          :disabled="page >= totalPages"
          @click="page += 1"
        />
      </div>
    </div>
  </div>
</template>
