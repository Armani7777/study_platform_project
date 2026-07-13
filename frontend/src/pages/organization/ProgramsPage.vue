<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { programService } from '@/services/catalog.service'
import type { EducationalProgram } from '@/types'

const columns: TableColumn<EducationalProgram>[] = [
  { key: 'code', label: 'Code', sortable: true },
  { key: 'name', label: 'Name', sortable: true },
  { key: 'facultyName', label: 'Faculty', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Educational Programs"
    description="Bachelor programs offered by faculties."
    :breadcrumbs="[{ label: 'Organization' }, { label: 'Educational Programs' }]"
    :columns="columns"
    :loader="programService.list"
    search-placeholder="Search programs…"
    action-label="Add program"
  />
</template>
