<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { academicYearService } from '@/services/catalog.service'
import type { AcademicYear } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<AcademicYear>[]>(() => [
  { key: 'name', label: t('common.name'), sortable: true },
  { key: 'startDate', label: t('common.start'), sortable: true },
  { key: 'endDate', label: t('common.end'), sortable: true },
])
</script>

<template>
  <ResourceListPage
    :title="t('pages.academicYears.title')"
    :description="t('pages.academicYears.description')"
    :breadcrumbs="[{ label: t('nav.academicCatalog') }, { label: t('nav.academicYears') }]"
    :columns="columns"
    :loader="academicYearService.list"
    :search-placeholder="t('pages.academicYears.search')"
    :action-label="t('pages.academicYears.add')"
  />
</template>
