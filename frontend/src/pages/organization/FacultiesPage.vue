<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import AppInput from '@/components/ui/AppInput.vue'
import AppSelect from '@/components/ui/AppSelect.vue'
import type { SelectOption } from '@/components/ui/AppSelect.vue'
import type { TableColumn } from '@/components/ui/table'
import { facultyService, universityService } from '@/services/catalog.service'
import type { Faculty, FacultyWrite } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<Faculty>[]>(() => [
  { key: 'code', label: t('common.code'), sortable: true },
  { key: 'name', label: t('common.name'), sortable: true },
  { key: 'universityName', label: t('common.university'), sortable: true },
])

const universityOptions = ref<SelectOption[]>([])

onMounted(async () => {
  const data = await universityService.list()
  universityOptions.value = data.results.map((item) => ({
    value: item.id,
    label: `${item.code} — ${item.name}`,
  }))
})

function emptyForm(): FacultyWrite {
  return { universityId: 0, name: '', code: '' }
}

function rowToForm(row: Faculty): FacultyWrite {
  return { universityId: row.universityId, name: row.name, code: row.code }
}

function create(payload: Record<string, unknown>) {
  return facultyService.create({
    ...payload,
    universityId: Number(payload.universityId),
  } as FacultyWrite)
}

function update(id: number, payload: Record<string, unknown>) {
  return facultyService.update(id, {
    ...payload,
    universityId: Number(payload.universityId),
  } as FacultyWrite)
}
</script>

<template>
  <ResourceListPage
    :title="t('pages.faculties.title')"
    :description="t('pages.faculties.description')"
    :breadcrumbs="[{ label: t('nav.organization') }, { label: t('nav.faculties') }]"
    :columns="columns"
    :loader="facultyService.list"
    :search-placeholder="t('pages.faculties.search')"
    :action-label="t('pages.faculties.add')"
    :empty-form="emptyForm"
    :row-to-form="rowToForm"
    :get-row-label="(row) => `${row.code} — ${row.name}`"
    :create="create"
    :update="update"
    :remove="facultyService.remove"
  >
    <template #form="{ form }">
      <AppSelect
        :model-value="form.universityId as number"
        :label="t('common.university')"
        :options="universityOptions"
        :placeholder="t('pages.faculties.selectUniversity')"
        @update:model-value="form.universityId = Number($event)"
      />
      <AppInput
        :model-value="String(form.name ?? '')"
        :label="t('common.name')"
        placeholder="Computer Science"
        @update:model-value="form.name = $event"
      />
      <AppInput
        :model-value="String(form.code ?? '')"
        :label="t('common.code')"
        placeholder="CS"
        @update:model-value="form.code = $event"
      />
    </template>
  </ResourceListPage>
</template>
