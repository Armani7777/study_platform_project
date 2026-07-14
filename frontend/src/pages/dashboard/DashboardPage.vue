<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { storeToRefs } from 'pinia'
import { useRouter } from 'vue-router'
import AppButton from '@/components/ui/AppButton.vue'
import AppCard from '@/components/ui/AppCard.vue'
import AppLoader from '@/components/ui/AppLoader.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppTable from '@/components/ui/AppTable.vue'
import type { TableColumn } from '@/components/ui/table'
import { operationsService } from '@/services/operations.service'
import { useAuthStore } from '@/stores/auth.store'
import type {
  AdministratorDashboard,
  RoleDashboard,
  ScheduleRow,
  TeachingAssignment,
} from '@/types'

const { t } = useI18n()
const auth = useAuthStore()
const { user } = storeToRefs(auth)
const router = useRouter()

const loading = ref(true)
const dashboard = ref<RoleDashboard | null>(null)
const error = ref<string | null>(null)

const role = computed(() => user.value?.role || 'administrator')

const scheduleColumns = computed<TableColumn<ScheduleRow>[]>(() => [
  { key: 'time', label: t('table.time'), sortable: true },
  { key: 'subjectName', label: t('table.subject'), sortable: true },
  { key: 'groupName', label: t('table.group'), sortable: true },
  { key: 'teacherName', label: t('table.teacher'), sortable: true },
  { key: 'classroom', label: t('table.room'), sortable: true },
])

const assignmentColumns = computed<TableColumn<TeachingAssignment>[]>(() => [
  { key: 'subjectCode', label: t('table.code'), sortable: true },
  { key: 'subjectName', label: t('table.subject'), sortable: true },
  { key: 'groupName', label: t('table.group'), sortable: true },
  { key: 'teacherName', label: t('table.teacher'), sortable: true },
  { key: 'semesterLabel', label: t('table.semester'), sortable: true },
])

const adminCards = computed(() => {
  const d = dashboard.value as AdministratorDashboard | null
  if (!d || d.role !== 'administrator') return []
  return [
    { label: t('dashboard.students'), value: d.stats.students, icon: 'pi pi-users' },
    { label: t('dashboard.teachers'), value: d.stats.teachers, icon: 'pi pi-user' },
    { label: t('dashboard.groups'), value: d.stats.groups, icon: 'pi pi-id-card' },
    { label: t('dashboard.assignments'), value: d.stats.teachingAssignments, icon: 'pi pi-bookmark' },
    {
      label: t('dashboard.scheduledClasses'),
      value: d.stats.scheduledClasses,
      icon: 'pi pi-clock',
    },
  ]
})

const teacherCards = computed(() => {
  if (dashboard.value?.role !== 'teacher') return []
  const d = dashboard.value
  return [
    { label: t('dashboard.courses'), value: d.stats.assignedCourses },
    { label: t('dashboard.groups'), value: d.stats.assignedGroups },
    { label: t('dashboard.weeklyClasses'), value: d.stats.weeklyClasses },
    { label: t('dashboard.today'), value: d.stats.todayClasses },
  ]
})

const studentCards = computed(() => {
  if (dashboard.value?.role !== 'student') return []
  const d = dashboard.value
  return [
    { label: t('dashboard.todayClassesCount'), value: d.stats.todayClasses },
    { label: t('dashboard.currentSubjects'), value: d.stats.currentSubjects },
    { label: t('dashboard.weeklyClasses'), value: d.stats.weeklyClasses },
  ]
})

onMounted(async () => {
  loading.value = true
  error.value = null
  try {
    dashboard.value = await operationsService.dashboard({
      role: role.value,
      teacherId: user.value?.teacherId,
      studentId: user.value?.studentId,
      email: user.value?.email,
    })
  } catch (e) {
    error.value = e instanceof Error ? e.message : t('dashboard.loadFailed')
  } finally {
    loading.value = false
  }
})

const pageTitle = computed(() => {
  if (role.value === 'teacher') return t('dashboard.teacherTitle')
  if (role.value === 'student') return t('dashboard.studentTitle')
  return t('dashboard.adminTitle')
})

const pageDescription = computed(() => {
  if (role.value === 'teacher') return t('dashboard.teacherDesc')
  if (role.value === 'student') return t('dashboard.studentDesc')
  return t('dashboard.adminDesc')
})

const signedInAs = computed(() => {
  if (!user.value) return ''
  const uni = user.value.universityName ? ` · ${user.value.universityName}` : ''
  return `${user.value.fullName} · ${user.value.role}${uni}`
})
</script>

<template>
  <div>
    <AppPageHeader
      :title="pageTitle"
      :description="pageDescription"
      :breadcrumbs="[{ label: t('common.home') }, { label: t('nav.dashboard') }]"
    >
      <template v-if="role === 'administrator'" #actions>
        <AppButton
          :label="t('dashboard.createGroup')"
          variant="secondary"
          @click="router.push('/groups')"
        />
        <AppButton :label="t('dashboard.assignTeacher')" @click="router.push('/assign-teacher')" />
      </template>
    </AppPageHeader>

    <p v-if="signedInAs && !loading" class="mb-4 text-sm text-surface-500">
      Signed in as <span class="font-medium capitalize text-surface-800">{{ signedInAs }}</span>
    </p>

    <AppLoader v-if="loading" />
    <p v-else-if="error" class="text-sm text-red-600">{{ error }}</p>

    <template v-else-if="dashboard?.role === 'administrator'">
      <div class="grid gap-4 sm:grid-cols-2 xl:grid-cols-5">
        <article
          v-for="card in adminCards"
          :key="card.label"
          class="rounded-2xl border border-surface-200 bg-white p-4 shadow-(--shadow-app)"
        >
          <div class="flex items-center justify-between">
            <p class="text-sm text-surface-500">{{ card.label }}</p>
            <span class="flex h-9 w-9 items-center justify-center rounded-xl bg-brand-50 text-brand-700">
              <i :class="card.icon" />
            </span>
          </div>
          <p class="mt-3 text-3xl font-semibold tracking-tight text-surface-900">
            {{ card.value.toLocaleString() }}
          </p>
        </article>
      </div>

      <div class="mt-6 grid gap-4 xl:grid-cols-2">
        <AppCard
          :title="t('dashboard.todayClasses')"
          :subtitle="t('dashboard.acrossGroups')"
          flush
        >
          <AppTable
            embedded
            :columns="scheduleColumns"
            :rows="dashboard.todayClasses"
            :page-size="6"
            :empty-title="t('dashboard.noClassesToday')"
          />
        </AppCard>
        <AppCard
          :title="t('dashboard.teacherWorkload')"
          :subtitle="t('dashboard.workloadSubtitle')"
        >
          <ul class="divide-y divide-surface-100">
            <li
              v-for="row in dashboard.workload"
              :key="row.teacherId"
              class="flex items-center justify-between py-3 text-sm"
            >
              <div>
                <p class="font-medium text-surface-900">{{ row.teacherName }}</p>
                <p class="text-surface-500">{{ row.universityName }}</p>
              </div>
              <p class="text-surface-600">
                {{
                  t('dashboard.coursesClasses', {
                    courses: row.assignmentCount,
                    classes: row.classCount,
                  })
                }}
              </p>
            </li>
          </ul>
        </AppCard>
      </div>

      <div class="mt-4 grid gap-4 xl:grid-cols-2">
        <AppCard
          :title="t('dashboard.recentEnrollments')"
          :subtitle="t('dashboard.enrollmentsSubtitle')"
        >
          <ul class="divide-y divide-surface-100">
            <li
              v-for="item in dashboard.recentEnrollments"
              :key="item.id"
              class="py-3 text-sm"
            >
              <p class="font-medium text-surface-900">{{ item.studentName }} → {{ item.groupName }}</p>
              <p class="text-surface-500">{{ item.studentEmail }}</p>
            </li>
          </ul>
        </AppCard>
        <AppCard
          :title="t('dashboard.recentAssignments')"
          :subtitle="t('dashboard.assignmentsSubtitle')"
          flush
        >
          <AppTable
            embedded
            :columns="assignmentColumns"
            :rows="dashboard.recentAssignments"
            :page-size="5"
          />
        </AppCard>
      </div>
    </template>

    <template v-else-if="dashboard?.role === 'teacher'">
      <div class="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <article
          v-for="card in teacherCards"
          :key="card.label"
          class="rounded-2xl border border-surface-200 bg-white p-4 shadow-(--shadow-app)"
        >
          <p class="text-sm text-surface-500">{{ card.label }}</p>
          <p class="mt-2 text-3xl font-semibold text-surface-900">{{ card.value }}</p>
        </article>
      </div>

      <div class="mt-6 grid gap-4 xl:grid-cols-2">
        <AppCard :title="t('dashboard.todayClasses')" :subtitle="dashboard.teacherName" flush>
          <AppTable
            embedded
            :columns="scheduleColumns"
            :rows="dashboard.todayClasses"
            :page-size="8"
          />
        </AppCard>
        <AppCard
          :title="t('dashboard.assignedGroups')"
          :subtitle="t('dashboard.assignedGroupsSubtitle')"
        >
          <ul class="divide-y divide-surface-100">
            <li
              v-for="g in dashboard.assignedGroups"
              :key="`${g.groupId}-${g.subjectName}`"
              class="py-3 text-sm"
            >
              <p class="font-medium text-surface-900">{{ g.groupName }} · {{ g.subjectName }}</p>
              <p class="text-surface-500">{{ g.semesterLabel }}</p>
            </li>
          </ul>
        </AppCard>
      </div>
    </template>

    <template v-else-if="dashboard?.role === 'student'">
      <div class="grid gap-4 sm:grid-cols-3">
        <article
          v-for="card in studentCards"
          :key="card.label"
          class="rounded-2xl border border-surface-200 bg-white p-4 shadow-(--shadow-app)"
        >
          <p class="text-sm text-surface-500">{{ card.label }}</p>
          <p class="mt-2 text-3xl font-semibold text-surface-900">{{ card.value }}</p>
        </article>
      </div>

      <div class="mt-6 grid gap-4 xl:grid-cols-2">
        <AppCard :title="t('dashboard.todaySchedule')" :subtitle="dashboard.studentName" flush>
          <AppTable
            embedded
            :columns="scheduleColumns"
            :rows="dashboard.todayClasses"
            :page-size="8"
          />
        </AppCard>
        <AppCard
          :title="t('dashboard.academicProfile')"
          :subtitle="t('dashboard.currentEnrollment')"
        >
          <div v-if="dashboard.enrollment" class="space-y-3 text-sm">
            <p>
              <span class="text-surface-500">{{ t('dashboard.group') }}:</span>
              {{ dashboard.enrollment.groupName }}
            </p>
            <p>
              <span class="text-surface-500">{{ t('dashboard.program') }}:</span>
              {{ dashboard.enrollment.programName }}
            </p>
            <p>
              <span class="text-surface-500">{{ t('dashboard.curriculum') }}:</span>
              {{ dashboard.enrollment.curriculumName }}
            </p>
            <p>
              <span class="text-surface-500">{{ t('dashboard.admissionYear') }}:</span>
              {{ dashboard.enrollment.admissionYear }}
            </p>
          </div>
          <p v-else class="text-sm text-surface-500">{{ t('dashboard.notEnrolled') }}</p>
        </AppCard>
      </div>

      <AppCard
        class="mt-4"
        :title="t('dashboard.currentSubjects')"
        :subtitle="t('dashboard.subjectsSubtitle')"
        flush
      >
        <AppTable embedded :columns="assignmentColumns" :rows="dashboard.currentSubjects" />
      </AppCard>
    </template>
  </div>
</template>
