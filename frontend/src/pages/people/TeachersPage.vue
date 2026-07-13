<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { teacherService } from '@/services/catalog.service'
import type { Teacher } from '@/types'

const columns: TableColumn<Teacher>[] = [
  { key: 'fullName', label: 'Name', sortable: true },
  { key: 'email', label: 'Email', sortable: true },
  { key: 'universityName', label: 'University', sortable: true },
  { key: 'status', label: 'Status', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Teachers"
    description="Teaching staff profiles linked to universities."
    :breadcrumbs="[{ label: 'People' }, { label: 'Teachers' }]"
    :columns="columns"
    :loader="teacherService.list"
    search-placeholder="Search teachers…"
    action-label="Add teacher"
  />
</template>
