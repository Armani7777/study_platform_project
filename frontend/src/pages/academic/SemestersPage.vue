<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { semesterService } from '@/services/catalog.service'
import type { Semester } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<Semester>[]>(() => [
  { key: 'academicYearName', label: t('table.academicYear'), sortable: true },
  { key: 'semesterType', label: t('common.type'), sortable: true },
  { key: 'startDate', label: t('common.start'), sortable: true },
  { key: 'endDate', label: t('common.end'), sortable: true },
])
</script>

<template>
  <ResourceListPage
    :title="t('pages.semesters.title')"
    :description="t('pages.semesters.description')"
    :breadcrumbs="[{ label: t('nav.academicCatalog') }, { label: t('nav.semesters') }]"
    :columns="columns"
    :loader="semesterService.list"
    :search-placeholder="t('pages.semesters.search')"
    :action-label="t('pages.semesters.add')"
  />
</template>
