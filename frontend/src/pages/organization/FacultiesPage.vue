<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { facultyService } from '@/services/catalog.service'
import type { Faculty } from '@/types'

const columns: TableColumn<Faculty>[] = [
  { key: 'code', label: 'Code', sortable: true },
  { key: 'name', label: 'Name', sortable: true },
  { key: 'universityName', label: 'University', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Faculties"
    description="Organize faculties within the selected university."
    :breadcrumbs="[{ label: 'Organization' }, { label: 'Faculties' }]"
    :columns="columns"
    :loader="facultyService.list"
    search-placeholder="Search faculties…"
    action-label="Add faculty"
  />
</template>
