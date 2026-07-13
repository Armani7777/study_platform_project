<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { academicYearService } from '@/services/catalog.service'
import type { AcademicYear } from '@/types'

const columns: TableColumn<AcademicYear>[] = [
  { key: 'name', label: 'Name', sortable: true },
  { key: 'startDate', label: 'Start', sortable: true },
  { key: 'endDate', label: 'End', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Academic Years"
    description="Calendar years scoped to each university."
    :breadcrumbs="[{ label: 'Academic' }, { label: 'Academic Years' }]"
    :columns="columns"
    :loader="academicYearService.list"
    search-placeholder="Search years…"
    action-label="Add academic year"
  />
</template>
