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
const subjects = ref<TeachingAssignment[]>([])

const columns = computed<TableColumn<TeachingAssignment>[]>(() => [
  { key: 'subjectCode', label: t('common.code'), sortable: true },
  { key: 'subjectName', label: t('common.subject'), sortable: true },
  { key: 'teacherName', label: t('common.teacher'), sortable: true },
  { key: 'semesterLabel', label: t('common.semester'), sortable: true },
])

onMounted(async () => {
  const dash = await operationsService.dashboard({
    role: 'student',
    studentId: user.value?.studentId,
    email: user.value?.email,
  })
  subjects.value = dash.role === 'student' ? dash.currentSubjects : []
  loading.value = false
})
</script>

<template>
  <div>
    <AppPageHeader
      :title="t('pages.mySubjects.title')"
      :description="t('pages.mySubjects.description')"
      :breadcrumbs="[{ label: t('nav.myStudies') }, { label: t('nav.mySubjects') }]"
    />
    <AppLoader v-if="loading" />
    <AppCard v-else :title="t('pages.mySubjects.cardTitle')" flush>
      <AppTable
        embedded
        :columns="columns"
        :rows="subjects"
        :empty-title="t('pages.mySubjects.empty')"
      />
    </AppCard>
  </div>
</template>
