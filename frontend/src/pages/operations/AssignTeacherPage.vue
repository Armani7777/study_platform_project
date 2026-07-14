<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import AppButton from '@/components/ui/AppButton.vue'
import AppCard from '@/components/ui/AppCard.vue'
import AppCheckbox from '@/components/ui/AppCheckbox.vue'
import AppFormStack from '@/components/ui/AppFormStack.vue'
import AppLoader from '@/components/ui/AppLoader.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppSelect from '@/components/ui/AppSelect.vue'
import type { SelectOption } from '@/components/ui/AppSelect.vue'
import AppTable from '@/components/ui/AppTable.vue'
import type { TableColumn } from '@/components/ui/table'
import {
  groupService,
  semesterService,
  subjectService,
  teacherService,
} from '@/services/catalog.service'
import { operationsService } from '@/services/operations.service'
import type { TeachingAssignment } from '@/types'

const { t } = useI18n()

const loading = ref(true)
const saving = ref(false)
const error = ref<string | null>(null)
const success = ref<string | null>(null)
const reassign = ref(false)

const subjectOptions = ref<SelectOption[]>([])
const teacherOptions = ref<SelectOption[]>([])
const semesterOptions = ref<SelectOption[]>([])
const groupOptions = ref<SelectOption[]>([])
const assignments = ref<TeachingAssignment[]>([])

const form = ref({
  subjectId: 0,
  teacherId: 0,
  semesterId: 0,
  groupId: 0,
})

const columns = computed<TableColumn<TeachingAssignment>[]>(() => [
  { key: 'subjectCode', label: t('common.subject'), sortable: true },
  { key: 'subjectName', label: t('common.name'), sortable: true },
  { key: 'teacherName', label: t('common.teacher'), sortable: true },
  { key: 'groupName', label: t('common.group'), sortable: true },
  { key: 'semesterLabel', label: t('common.semester'), sortable: true },
  { key: 'scheduleCount', label: t('common.classes'), sortable: true },
])

async function load() {
  loading.value = true
  try {
    const [subjects, teachers, semesters, groups, assignmentPage] = await Promise.all([
      subjectService.list(),
      teacherService.list(),
      semesterService.list(),
      groupService.list(),
      operationsService.listAssignments(),
    ])
    subjectOptions.value = subjects.results.map((s) => ({
      value: s.id,
      label: `${s.code} — ${s.name}`,
    }))
    teacherOptions.value = teachers.results.map((teacher) => ({
      value: teacher.id,
      label: `${teacher.fullName} · ${teacher.universityName}`,
    }))
    semesterOptions.value = semesters.results.map((s) => ({
      value: s.id,
      label: `${s.academicYearName} · ${s.semesterType === 'fall' ? t('semesterType.fall') : t('semesterType.spring')}`,
    }))
    groupOptions.value = groups.results.map((g) => ({
      value: g.id,
      label: `${g.name} · ${g.programName}`,
    }))
    assignments.value = assignmentPage.results
  } finally {
    loading.value = false
  }
}

onMounted(load)

async function submit() {
  saving.value = true
  error.value = null
  success.value = null
  try {
    const row = await operationsService.assignTeacher({
      subjectId: Number(form.value.subjectId),
      teacherId: Number(form.value.teacherId),
      semesterId: Number(form.value.semesterId),
      groupId: Number(form.value.groupId),
      reassign: reassign.value,
    })
    success.value = t('pages.assignTeacher.success', {
      teacher: row.teacherName,
      subject: row.subjectCode,
      group: row.groupName,
    })
    form.value = { subjectId: 0, teacherId: 0, semesterId: 0, groupId: 0 }
    reassign.value = false
    const page = await operationsService.listAssignments()
    assignments.value = page.results
  } catch (e) {
    error.value = e instanceof Error ? e.message : t('pages.assignTeacher.failed')
  } finally {
    saving.value = false
  }
}
</script>

<template>
  <div>
    <AppPageHeader
      :title="t('pages.assignTeacher.title')"
      :description="t('pages.assignTeacher.description')"
      :breadcrumbs="[{ label: t('nav.academicOperations') }, { label: t('nav.assignTeacher') }]"
    />

    <AppLoader v-if="loading" />

    <div v-else class="grid items-start gap-5 xl:grid-cols-5">
      <AppCard
        class="xl:col-span-2"
        :title="t('pages.assignTeacher.formTitle')"
        :subtitle="t('pages.assignTeacher.formSubtitle')"
      >
        <AppFormStack>
          <AppSelect
            :model-value="form.semesterId"
            :label="t('common.semester')"
            :options="semesterOptions"
            :placeholder="t('pages.assignTeacher.selectSemester')"
            @update:model-value="form.semesterId = Number($event)"
          />
          <AppSelect
            :model-value="form.groupId"
            :label="t('pages.assignTeacher.studentGroup')"
            :options="groupOptions"
            :placeholder="t('pages.assignTeacher.selectGroup')"
            @update:model-value="form.groupId = Number($event)"
          />
          <AppSelect
            :model-value="form.subjectId"
            :label="t('common.subject')"
            :options="subjectOptions"
            :placeholder="t('pages.assignTeacher.selectSubject')"
            @update:model-value="form.subjectId = Number($event)"
          />
          <AppSelect
            :model-value="form.teacherId"
            :label="t('common.teacher')"
            :options="teacherOptions"
            :placeholder="t('pages.assignTeacher.selectTeacher')"
            @update:model-value="form.teacherId = Number($event)"
          />

          <AppCheckbox v-model="reassign" :label="t('pages.assignTeacher.reassign')" />

          <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
          <p v-if="success" class="text-sm text-emerald-700">{{ success }}</p>

          <div class="pt-1">
            <AppButton
              class="w-full"
              :label="t('pages.assignTeacher.submit')"
              :loading="saving"
              @click="submit"
            />
          </div>
        </AppFormStack>
      </AppCard>

      <AppCard
        class="xl:col-span-3"
        :title="t('pages.assignTeacher.listTitle')"
        :subtitle="t('pages.assignTeacher.listSubtitle')"
        flush
      >
        <AppTable embedded :columns="columns" :rows="assignments" />
      </AppCard>
    </div>
  </div>
</template>
