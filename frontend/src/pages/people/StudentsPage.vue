<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { studentService } from '@/services/catalog.service'
import type { Student } from '@/types'

const columns: TableColumn<Student>[] = [
  { key: 'fullName', label: 'Name', sortable: true },
  { key: 'email', label: 'Email', sortable: true },
  { key: 'groupName', label: 'Group', sortable: true },
  { key: 'status', label: 'Status', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Students"
    description="Student profiles. Group membership is historical via Enrollment on the backend."
    :breadcrumbs="[{ label: 'People' }, { label: 'Students' }]"
    :columns="columns"
    :loader="studentService.list"
    search-placeholder="Search students…"
    action-label="Add student"
  />
</template>
