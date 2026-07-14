<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRouter } from 'vue-router'
import AppButton from '@/components/ui/AppButton.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppTable from '@/components/ui/AppTable.vue'
import type { TableColumn } from '@/components/ui/table'
import { operationsService } from '@/services/operations.service'
import type { ScheduleRow } from '@/types'

const { t } = useI18n()
const router = useRouter()
const loading = ref(true)
const rows = ref<ScheduleRow[]>([])

const columns = computed<TableColumn<ScheduleRow>[]>(() => [
  { key: 'dayOfWeek', label: t('common.day'), sortable: true },
  { key: 'time', label: t('common.time'), sortable: true },
  { key: 'subjectName', label: t('common.subject'), sortable: true },
  { key: 'groupName', label: t('common.group'), sortable: true },
  { key: 'teacherName', label: t('common.teacher'), sortable: true },
  { key: 'classroom', label: t('common.classroom'), sortable: true },
])

onMounted(async () => {
  const data = await operationsService.listSchedules()
  rows.value = data.results
  loading.value = false
})
</script>

<template>
  <div>
    <AppPageHeader
      :title="t('pages.schedule.title')"
      :description="t('pages.schedule.description')"
      :breadcrumbs="[{ label: t('nav.education') }, { label: t('nav.scheduleOverview') }]"
    >
      <template #actions>
        <AppButton
          :label="t('pages.schedule.build')"
          icon="pi pi-calendar-plus"
          @click="router.push('/build-schedule')"
        />
      </template>
    </AppPageHeader>

    <AppTable
      :columns="columns"
      :rows="rows"
      :loading="loading"
      :search-placeholder="t('pages.schedule.search')"
      :empty-title="t('pages.schedule.emptyTitle')"
      :empty-description="t('pages.schedule.emptyDesc')"
    />
  </div>
</template>
