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
import type { TeachingAssignment } from '@/types'

const { t } = useI18n()
const auth = useAuthStore()
const { user } = storeToRefs(auth)
const loading = ref(true)
const courses = ref<TeachingAssignment[]>([])

const columns = computed<TableColumn<TeachingAssignment>[]>(() => [
  { key: 'subjectCode', label: t('common.code'), sortable: true },
  { key: 'subjectName', label: t('common.subject'), sortable: true },
  { key: 'groupName', label: t('common.group'), sortable: true },
  { key: 'semesterLabel', label: t('common.semester'), sortable: true },
  { key: 'scheduleCount', label: t('table.weeklySlots'), sortable: true },
])

onMounted(async () => {
  const data = await operationsService.listAssignments({
    teacherId: user.value?.teacherId || undefined,
  })
  courses.value = data.results
  loading.value = false
})
</script>

<template>
  <div>
    <AppPageHeader
      :title="t('pages.myCourses.title')"
      :description="t('pages.myCourses.description')"
      :breadcrumbs="[{ label: t('nav.myTeaching') }, { label: t('nav.myCourses') }]"
    />
    <AppLoader v-if="loading" />
    <AppCard v-else :title="t('pages.myCourses.cardTitle')" flush>
      <AppTable
        embedded
        :columns="columns"
        :rows="courses"
        :empty-title="t('pages.myCourses.empty')"
      />
    </AppCard>
  </div>
</template>
