<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { semesterService } from '@/services/catalog.service'
import type { Semester } from '@/types'

const columns: TableColumn<Semester>[] = [
  { key: 'academicYearName', label: 'Academic year', sortable: true },
  { key: 'semesterType', label: 'Type', sortable: true },
  { key: 'startDate', label: 'Start', sortable: true },
  { key: 'endDate', label: 'End', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Semesters"
    description="Fall and spring periods within academic years."
    :breadcrumbs="[{ label: 'Academic' }, { label: 'Semesters' }]"
    :columns="columns"
    :loader="semesterService.list"
    search-placeholder="Search semesters…"
    action-label="Add semester"
  />
</template>
