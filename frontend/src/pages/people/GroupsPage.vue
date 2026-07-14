<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import AppButton from '@/components/ui/AppButton.vue'
import AppFormStack from '@/components/ui/AppFormStack.vue'
import AppLoader from '@/components/ui/AppLoader.vue'
import AppModal from '@/components/ui/AppModal.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppSelect from '@/components/ui/AppSelect.vue'
import type { SelectOption } from '@/components/ui/AppSelect.vue'
import AppInput from '@/components/ui/AppInput.vue'
import AppTable from '@/components/ui/AppTable.vue'
import type { TableColumn } from '@/components/ui/table'
import { curriculumService, programService, studentService } from '@/services/catalog.service'
import { operationsService } from '@/services/operations.service'
import type { EnrollmentRecord, Student, StudentGroup } from '@/types'

const { t } = useI18n()

const loading = ref(true)
const groups = ref<StudentGroup[]>([])
const error = ref<string | null>(null)

const createOpen = ref(false)
const enrollOpen = ref(false)
const rosterOpen = ref(false)
const saving = ref(false)

const programOptions = ref<SelectOption[]>([])
const curriculumOptions = ref<SelectOption[]>([])
const unassignedStudents = ref<SelectOption[]>([])

const createForm = ref({
  educationalProgramId: 0,
  curriculumId: 0,
  name: '',
  admissionYear: new Date().getFullYear(),
})

const enrollForm = ref({
  groupId: 0,
  studentId: 0,
})

const selectedGroup = ref<StudentGroup | null>(null)
const roster = ref<EnrollmentRecord[]>([])

const columns = computed<TableColumn<StudentGroup>[]>(() => [
  { key: 'name', label: t('common.group'), sortable: true },
  { key: 'programName', label: t('common.program'), sortable: true },
  { key: 'curriculumName', label: t('common.curriculum'), sortable: true },
  { key: 'admissionYear', label: t('table.admissionYear'), sortable: true },
  { key: 'studentCount', label: t('table.students'), sortable: true },
])

const rosterColumns = computed<TableColumn<EnrollmentRecord>[]>(() => [
  { key: 'studentName', label: t('common.student'), sortable: true },
  { key: 'studentEmail', label: t('common.email'), sortable: true },
  { key: 'status', label: t('common.status'), sortable: true },
])

async function loadGroups() {
  loading.value = true
  error.value = null
  try {
    const data = await operationsService.listGroups()
    groups.value = data.results
  } catch (e) {
    error.value = e instanceof Error ? e.message : t('pages.groups.loadFailed')
  } finally {
    loading.value = false
  }
}

async function loadPrograms() {
  const data = await programService.list()
  programOptions.value = data.results.map((p) => ({
    value: p.id,
    label: `${p.code} — ${p.name}`,
  }))
}

async function loadCurricula(programId: number) {
  if (!programId) {
    curriculumOptions.value = []
    return
  }
  const data = await curriculumService.list('', programId)
  curriculumOptions.value = data.results.map((c) => ({
    value: c.id,
    label: `${c.name} (${c.validFrom})`,
  }))
}

async function loadUnassignedStudents() {
  const data = await studentService.list('', true)
  unassignedStudents.value = data.results.map((s: Student) => ({
    value: s.id,
    label: `${s.fullName} · ${s.email}`,
  }))
}

watch(
  () => createForm.value.educationalProgramId,
  async (programId) => {
    createForm.value.curriculumId = 0
    await loadCurricula(Number(programId) || 0)
  },
)

onMounted(async () => {
  await Promise.all([loadGroups(), loadPrograms()])
})

function openCreate() {
  createForm.value = {
    educationalProgramId: 0,
    curriculumId: 0,
    name: '',
    admissionYear: new Date().getFullYear(),
  }
  curriculumOptions.value = []
  error.value = null
  createOpen.value = true
}

async function submitCreate() {
  saving.value = true
  error.value = null
  try {
    await operationsService.createGroup({
      educationalProgramId: Number(createForm.value.educationalProgramId),
      curriculumId: Number(createForm.value.curriculumId),
      name: createForm.value.name,
      admissionYear: Number(createForm.value.admissionYear),
    })
    createOpen.value = false
    await loadGroups()
  } catch (e) {
    error.value = e instanceof Error ? e.message : t('pages.groups.createFailed')
  } finally {
    saving.value = false
  }
}

async function openEnroll(group: StudentGroup) {
  selectedGroup.value = group
  enrollForm.value = { groupId: group.id, studentId: 0 }
  error.value = null
  await loadUnassignedStudents()
  enrollOpen.value = true
}

async function submitEnroll() {
  saving.value = true
  error.value = null
  try {
    await operationsService.enrollStudent({
      studentId: Number(enrollForm.value.studentId),
      groupId: Number(enrollForm.value.groupId),
    })
    enrollOpen.value = false
    await loadGroups()
  } catch (e) {
    error.value = e instanceof Error ? e.message : t('pages.groups.enrollFailed')
  } finally {
    saving.value = false
  }
}

async function openRoster(group: StudentGroup) {
  selectedGroup.value = group
  error.value = null
  rosterOpen.value = true
  const data = await operationsService.getRoster(group.id)
  roster.value = data.roster
}
</script>

<template>
  <div>
    <AppPageHeader
      :title="t('pages.groups.title')"
      :description="t('pages.groups.description')"
      :breadcrumbs="[{ label: t('nav.academicOperations') }, { label: t('nav.studentGroups') }]"
    >
      <template #actions>
        <AppButton :label="t('pages.groups.create')" icon="pi pi-plus" @click="openCreate" />
      </template>
    </AppPageHeader>

    <p v-if="error && !createOpen && !enrollOpen" class="mb-3 text-sm text-red-600">{{ error }}</p>

    <AppLoader v-if="loading" />

    <AppTable
      v-else
      :columns="columns"
      :rows="groups"
      :search-placeholder="t('pages.groups.search')"
      :empty-title="t('pages.groups.emptyTitle')"
      :empty-description="t('pages.groups.emptyDesc')"
    >
      <template #actions="{ row }">
        <div class="flex flex-wrap justify-end gap-2">
          <AppButton
            size="sm"
            variant="secondary"
            :label="t('pages.groups.roster')"
            @click="openRoster(row)"
          />
          <AppButton size="sm" :label="t('pages.groups.enroll')" @click="openEnroll(row)" />
        </div>
      </template>
    </AppTable>

    <AppModal
      :open="createOpen"
      :title="t('pages.groups.createTitle')"
      :description="t('pages.groups.createDesc')"
      @close="createOpen = false"
    >
      <AppFormStack>
        <AppSelect
          :model-value="createForm.educationalProgramId"
          :label="t('pages.groups.program')"
          :options="programOptions"
          :placeholder="t('pages.groups.selectProgram')"
          @update:model-value="createForm.educationalProgramId = Number($event)"
        />
        <AppSelect
          :model-value="createForm.curriculumId"
          :label="t('pages.groups.curriculumVersion')"
          :options="curriculumOptions"
          :placeholder="t('pages.groups.selectCurriculum')"
          @update:model-value="createForm.curriculumId = Number($event)"
        />
        <AppInput v-model="createForm.name" :label="t('pages.groups.groupName')" placeholder="SE-2501" />
        <AppInput
          :model-value="String(createForm.admissionYear)"
          :label="t('pages.groups.admissionYear')"
          type="number"
          @update:model-value="createForm.admissionYear = Number($event)"
        />
        <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
      </AppFormStack>
      <template #footer>
        <AppButton variant="secondary" :label="t('common.cancel')" @click="createOpen = false" />
        <AppButton :label="t('pages.groups.createSubmit')" :loading="saving" @click="submitCreate" />
      </template>
    </AppModal>

    <AppModal
      :open="enrollOpen"
      :title="t('pages.groups.enrollTitle')"
      :description="
        t('pages.groups.enrollDesc', {
          group: selectedGroup?.name || t('pages.groups.thisGroup'),
        })
      "
      @close="enrollOpen = false"
    >
      <AppFormStack>
        <AppSelect
          :model-value="enrollForm.studentId"
          :label="t('common.student')"
          :options="unassignedStudents"
          :placeholder="t('pages.groups.selectStudent')"
          @update:model-value="enrollForm.studentId = Number($event)"
        />
        <p v-if="!unassignedStudents.length" class="text-sm text-surface-500">
          {{ t('pages.groups.noUnassigned') }}
        </p>
        <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
      </AppFormStack>
      <template #footer>
        <AppButton variant="secondary" :label="t('common.cancel')" @click="enrollOpen = false" />
        <AppButton :label="t('pages.groups.enroll')" :loading="saving" @click="submitEnroll" />
      </template>
    </AppModal>

    <AppModal
      :open="rosterOpen"
      :title="t('pages.groups.rosterTitle')"
      :description="t('pages.groups.rosterDesc', { group: selectedGroup?.name || '' })"
      width="42rem"
      @close="rosterOpen = false"
    >
      <AppTable :columns="rosterColumns" :rows="roster" :page-size="12" />
      <template #footer>
        <AppButton variant="secondary" :label="t('common.close')" @click="rosterOpen = false" />
      </template>
    </AppModal>
  </div>
</template>
