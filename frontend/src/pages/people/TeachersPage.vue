<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { teacherService } from '@/services/catalog.service'
import type { Teacher } from '@/types'

const { t } = useI18n()

const columns = computed<TableColumn<Teacher>[]>(() => [
  { key: 'fullName', label: t('common.name'), sortable: true },
  { key: 'email', label: t('common.email'), sortable: true },
  { key: 'universityName', label: t('common.university'), sortable: true },
  { key: 'status', label: t('common.status'), sortable: true },
])
</script>

<template>
  <ResourceListPage
    :title="t('pages.teachers.title')"
    :description="t('pages.teachers.description')"
    :breadcrumbs="[{ label: t('nav.people') }, { label: t('nav.teachers') }]"
    :columns="columns"
    :loader="teacherService.list"
    :search-placeholder="t('pages.teachers.search')"
    :action-label="t('pages.teachers.add')"
  />
</template>
