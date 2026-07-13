<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { scheduleService } from '@/services/catalog.service'
import type { ScheduleRow } from '@/types'

const columns: TableColumn<ScheduleRow>[] = [
  { key: 'subjectName', label: 'Subject', sortable: true },
  { key: 'groupName', label: 'Group', sortable: true },
  { key: 'teacherName', label: 'Teacher', sortable: true },
  { key: 'dayOfWeek', label: 'Day', sortable: true },
  { key: 'time', label: 'Time', sortable: true },
  { key: 'classroom', label: 'Classroom', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Schedule"
    description="Weekly slots belonging to SubjectInstance, not bare Subject."
    :breadcrumbs="[{ label: 'Education' }, { label: 'Schedule' }]"
    :columns="columns"
    :loader="scheduleService.list"
    search-placeholder="Search schedule…"
    action-label="Add slot"
  />
</template>
