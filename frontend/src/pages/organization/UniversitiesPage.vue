<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import AppInput from '@/components/ui/AppInput.vue'
import type { TableColumn } from '@/components/ui/table'
import { universityService } from '@/services/catalog.service'
import type { University, UniversityWrite } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<University>[]>(() => [
  { key: 'code', label: t('common.code'), sortable: true },
  { key: 'name', label: t('common.name'), sortable: true },
  { key: 'createdAt', label: t('common.created'), sortable: true },
])

function emptyForm(): UniversityWrite {
  return { name: '', code: '' }
}

function rowToForm(row: University): UniversityWrite {
  return { name: row.name, code: row.code }
}

function create(payload: Record<string, unknown>) {
  return universityService.create(payload as unknown as UniversityWrite)
}

function update(id: number, payload: Record<string, unknown>) {
  return universityService.update(id, payload as unknown as UniversityWrite)
}
</script>

<template>
  <ResourceListPage
    :title="t('pages.universities.title')"
    :description="t('pages.universities.description')"
    :breadcrumbs="[{ label: t('nav.organization') }, { label: t('nav.universities') }]"
    :columns="columns"
    :loader="universityService.list"
    :search-placeholder="t('pages.universities.search')"
    :action-label="t('pages.universities.add')"
    :empty-form="emptyForm"
    :row-to-form="rowToForm"
    :get-row-label="(row) => `${row.code} — ${row.name}`"
    :create="create"
    :update="update"
    :remove="universityService.remove"
  >
    <template #form="{ form }">
      <AppInput
        :model-value="String(form.name ?? '')"
        :label="t('common.name')"
        placeholder="National Technical University"
        @update:model-value="form.name = $event"
      />
      <AppInput
        :model-value="String(form.code ?? '')"
        :label="t('common.code')"
        placeholder="NTU"
        @update:model-value="form.code = $event"
      />
    </template>
  </ResourceListPage>
</template>
