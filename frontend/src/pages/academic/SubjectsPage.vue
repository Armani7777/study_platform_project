<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import AppInput from '@/components/ui/AppInput.vue'
import type { TableColumn } from '@/components/ui/table'
import { subjectService } from '@/services/catalog.service'
import type { Subject, SubjectWrite } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<Subject>[]>(() => [
  { key: 'code', label: t('common.code'), sortable: true },
  { key: 'name', label: t('common.name'), sortable: true },
  { key: 'creditHours', label: t('common.credits'), sortable: true },
])

function emptyForm(): SubjectWrite {
  return { name: '', code: '', creditHours: 3, description: '' }
}

function rowToForm(row: Subject): SubjectWrite {
  return {
    name: row.name,
    code: row.code,
    creditHours: row.creditHours,
    description: row.description || '',
  }
}

function create(payload: Record<string, unknown>) {
  return subjectService.create({
    ...payload,
    creditHours: Number(payload.creditHours),
  } as SubjectWrite)
}

function update(id: number, payload: Record<string, unknown>) {
  return subjectService.update(id, {
    ...payload,
    creditHours: Number(payload.creditHours),
  } as SubjectWrite)
}
</script>

<template>
  <ResourceListPage
    :title="t('pages.subjects.title')"
    :description="t('pages.subjects.description')"
    :breadcrumbs="[{ label: t('nav.academicCatalog') }, { label: t('nav.subjects') }]"
    :columns="columns"
    :loader="subjectService.list"
    :search-placeholder="t('pages.subjects.search')"
    :action-label="t('pages.subjects.add')"
    :empty-form="emptyForm"
    :row-to-form="rowToForm"
    :get-row-label="(row) => `${row.code} — ${row.name}`"
    :create="create"
    :update="update"
    :remove="subjectService.remove"
  >
    <template #form="{ form }">
      <AppInput
        :model-value="String(form.name ?? '')"
        :label="t('common.name')"
        placeholder="Database Systems"
        @update:model-value="form.name = $event"
      />
      <AppInput
        :model-value="String(form.code ?? '')"
        :label="t('common.code')"
        placeholder="DB101"
        @update:model-value="form.code = $event"
      />
      <AppInput
        :model-value="String(form.creditHours ?? '')"
        :label="t('common.creditHours')"
        type="number"
        placeholder="5"
        @update:model-value="form.creditHours = Number($event)"
      />
      <AppInput
        :model-value="String(form.description ?? '')"
        :label="t('common.description')"
        :placeholder="t('pages.subjects.descPlaceholder')"
        @update:model-value="form.description = $event"
      />
    </template>
  </ResourceListPage>
</template>
