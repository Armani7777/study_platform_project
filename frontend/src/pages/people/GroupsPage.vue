<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { groupService } from '@/services/catalog.service'
import type { StudentGroup } from '@/types'

const columns: TableColumn<StudentGroup>[] = [
  { key: 'name', label: 'Group', sortable: true },
  { key: 'programName', label: 'Program', sortable: true },
  { key: 'admissionYear', label: 'Admission year', sortable: true },
  { key: 'studentCount', label: 'Students', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Student Groups"
    description="Cohorts tied to educational programs and curriculum versions."
    :breadcrumbs="[{ label: 'People' }, { label: 'Groups' }]"
    :columns="columns"
    :loader="groupService.list"
    search-placeholder="Search groups…"
    action-label="Add group"
  />
</template>
