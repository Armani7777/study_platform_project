<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { gradeService } from '@/services/catalog.service'
import type { GradeRow } from '@/types'

const columns: TableColumn<GradeRow>[] = [
  { key: 'studentName', label: 'Student', sortable: true },
  { key: 'subjectName', label: 'Subject', sortable: true },
  { key: 'groupName', label: 'Group', sortable: true },
  { key: 'finalScore', label: 'Score', sortable: true },
  { key: 'letterGrade', label: 'Letter', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Grades"
    description="Final grades only (v1). GPA is computed in services, not stored."
    :breadcrumbs="[{ label: 'Education' }, { label: 'Grades' }]"
    :columns="columns"
    :loader="gradeService.list"
    search-placeholder="Search grades…"
    action-label="Add grade"
  />
</template>
