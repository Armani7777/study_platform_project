<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import AppInput from '@/components/ui/AppInput.vue'
import AppSelect from '@/components/ui/AppSelect.vue'
import type { SelectOption } from '@/components/ui/AppSelect.vue'
import type { TableColumn } from '@/components/ui/table'
import { facultyService, programService } from '@/services/catalog.service'
import type { EducationalProgram, EducationalProgramWrite } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<EducationalProgram>[]>(() => [
  { key: 'code', label: t('common.code'), sortable: true },
  { key: 'name', label: t('common.name'), sortable: true },
  { key: 'facultyName', label: t('common.faculty'), sortable: true },
])

const facultyOptions = ref<SelectOption[]>([])

onMounted(async () => {
  const data = await facultyService.list()
  facultyOptions.value = data.results.map((item) => ({
    value: item.id,
    label: `${item.code} — ${item.name}`,
  }))
})

function emptyForm(): EducationalProgramWrite {
  return { facultyId: 0, name: '', code: '' }
}

function rowToForm(row: EducationalProgram): EducationalProgramWrite {
  return { facultyId: row.facultyId, name: row.name, code: row.code }
}

function create(payload: Record<string, unknown>) {
  return programService.create({
    ...payload,
    facultyId: Number(payload.facultyId),
  } as EducationalProgramWrite)
}

function update(id: number, payload: Record<string, unknown>) {
  return programService.update(id, {
    ...payload,
    facultyId: Number(payload.facultyId),
  } as EducationalProgramWrite)
}
</script>

<template>
  <ResourceListPage
    :title="t('pages.programs.title')"
    :description="t('pages.programs.description')"
    :breadcrumbs="[{ label: t('nav.organization') }, { label: t('nav.educationalPrograms') }]"
    :columns="columns"
    :loader="programService.list"
    :search-placeholder="t('pages.programs.search')"
    :action-label="t('pages.programs.add')"
    :empty-form="emptyForm"
    :row-to-form="rowToForm"
    :get-row-label="(row) => `${row.code} — ${row.name}`"
    :create="create"
    :update="update"
    :remove="programService.remove"
  >
    <template #form="{ form }">
      <AppSelect
        :model-value="form.facultyId as number"
        :label="t('common.faculty')"
        :options="facultyOptions"
        :placeholder="t('pages.programs.selectFaculty')"
        @update:model-value="form.facultyId = Number($event)"
      />
      <AppInput
        :model-value="String(form.name ?? '')"
        :label="t('common.name')"
        placeholder="Software Engineering"
        @update:model-value="form.name = $event"
      />
      <AppInput
        :model-value="String(form.code ?? '')"
        :label="t('common.code')"
        placeholder="SE"
        @update:model-value="form.code = $event"
      />
    </template>
  </ResourceListPage>
</template>
