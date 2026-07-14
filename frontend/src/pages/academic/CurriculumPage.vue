<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { curriculumService } from '@/services/catalog.service'
import type { Curriculum } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<Curriculum>[]>(() => [
  { key: 'programName', label: t('common.program'), sortable: true },
  { key: 'name', label: t('common.version'), sortable: true },
  { key: 'validFrom', label: t('table.validFrom'), sortable: true },
  { key: 'validTo', label: t('table.validTo'), sortable: true },
])
</script>

<template>
  <ResourceListPage
    :title="t('pages.curriculum.title')"
    :description="t('pages.curriculum.description')"
    :breadcrumbs="[{ label: t('nav.academicCatalog') }, { label: t('nav.curriculum') }]"
    :columns="columns"
    :loader="curriculumService.list"
    :search-placeholder="t('pages.curriculum.search')"
    :action-label="t('pages.curriculum.add')"
  />
</template>
