<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { universityService } from '@/services/catalog.service'
import type { University } from '@/types'

const columns: TableColumn<University>[] = [
  { key: 'code', label: 'Code', sortable: true },
  { key: 'name', label: 'Name', sortable: true },
  { key: 'createdAt', label: 'Created', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Universities"
    description="Manage multi-university tenants and organizational roots."
    :breadcrumbs="[{ label: 'Organization' }, { label: 'Universities' }]"
    :columns="columns"
    :loader="universityService.list"
    search-placeholder="Search universities…"
    action-label="Add university"
  />
</template>
