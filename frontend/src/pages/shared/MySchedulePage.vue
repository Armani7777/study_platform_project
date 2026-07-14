<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { storeToRefs } from 'pinia'
import AppCard from '@/components/ui/AppCard.vue'
import AppLoader from '@/components/ui/AppLoader.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppTable from '@/components/ui/AppTable.vue'
import type { TableColumn } from '@/components/ui/table'
import { operationsService } from '@/services/operations.service'
import { useAuthStore } from '@/stores/auth.store'
import type { ScheduleRow } from '@/types'

const { t } = useI18n()
const auth = useAuthStore()
const { user } = storeToRefs(auth)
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

const title = computed(() =>
  user.value?.role === 'student'
    ? t('pages.mySchedule.titleStudent')
    : t('pages.mySchedule.titleTeacher'),
)
const description = computed(() =>
  user.value?.role === 'student'
    ? t('pages.mySchedule.descStudent')
    : t('pages.mySchedule.descTeacher'),
)

onMounted(async () => {
  const params =
    user.value?.role === 'teacher'
      ? { teacherId: user.value.teacherId || undefined }
      : {}

  if (user.value?.role === 'student') {
    const dash = await operationsService.dashboard({
      role: 'student',
      studentId: user.value.studentId,
      email: user.value.email,
    })
    rows.value = dash.role === 'student' ? dash.weeklySchedule : []
  } else {
    const data = await operationsService.listSchedules(params)
    rows.value = data.results
  }
  loading.value = false
})
</script>

<template>
  <div>
    <AppPageHeader
      :title="title"
      :description="description"
      :breadcrumbs="[
        { label: user?.role === 'student' ? t('nav.myStudies') : t('nav.myTeaching') },
        { label: t('nav.mySchedule') },
      ]"
    />
    <AppLoader v-if="loading" />
    <AppCard v-else :title="t('pages.mySchedule.cardTitle')" flush>
      <AppTable
        embedded
        :columns="columns"
        :rows="rows"
        :empty-title="t('pages.mySchedule.empty')"
      />
    </AppCard>
  </div>
</template>
