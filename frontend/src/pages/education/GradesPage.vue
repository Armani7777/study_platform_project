<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { gradeService } from '@/services/catalog.service'
import type { GradeRow } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<GradeRow>[]>(() => [
  { key: 'studentName', label: t('common.student'), sortable: true },
  { key: 'subjectName', label: t('common.subject'), sortable: true },
  { key: 'groupName', label: t('common.group'), sortable: true },
  { key: 'finalScore', label: t('common.score'), sortable: true },
  { key: 'letterGrade', label: t('common.letter'), sortable: true },
])
</script>

<template>
  <ResourceListPage
    :title="t('pages.grades.title')"
    :description="t('pages.grades.description')"
    :breadcrumbs="[{ label: t('nav.education') }, { label: t('nav.grades') }]"
    :columns="columns"
    :loader="gradeService.list"
    :search-placeholder="t('pages.grades.search')"
    :action-label="t('pages.grades.add')"
  />
</template>
