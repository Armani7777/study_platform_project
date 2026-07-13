<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { subjectService } from '@/services/catalog.service'
import type { Subject } from '@/types'

const columns: TableColumn<Subject>[] = [
  { key: 'code', label: 'Code', sortable: true },
  { key: 'name', label: 'Name', sortable: true },
  { key: 'creditHours', label: 'Credits', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Subjects"
    description="Independent subject catalog shared across curricula."
    :breadcrumbs="[{ label: 'Academic' }, { label: 'Subjects' }]"
    :columns="columns"
    :loader="subjectService.list"
    search-placeholder="Search subjects…"
    action-label="Add subject"
  />
</template>
