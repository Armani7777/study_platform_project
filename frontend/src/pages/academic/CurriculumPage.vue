<script setup lang="ts">
import ResourceListPage from '@/components/common/ResourceListPage.vue'
import type { TableColumn } from '@/components/ui/table'
import { curriculumService } from '@/services/catalog.service'
import type { Curriculum } from '@/types'

const columns: TableColumn<Curriculum>[] = [
  { key: 'programName', label: 'Program', sortable: true },
  { key: 'name', label: 'Version', sortable: true },
  { key: 'validFrom', label: 'Valid from', sortable: true },
  { key: 'validTo', label: 'Valid to', sortable: true },
]
</script>

<template>
  <ResourceListPage
    title="Curriculum"
    description="Versioned study plans attached to educational programs."
    :breadcrumbs="[{ label: 'Academic' }, { label: 'Curriculum' }]"
    :columns="columns"
    :loader="curriculumService.list"
    search-placeholder="Search curricula…"
    action-label="Add curriculum"
  />
</template>
