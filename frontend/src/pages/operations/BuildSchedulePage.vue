<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import AppButton from '@/components/ui/AppButton.vue'
import AppCard from '@/components/ui/AppCard.vue'
import AppFormStack from '@/components/ui/AppFormStack.vue'
import AppInput from '@/components/ui/AppInput.vue'
import AppLoader from '@/components/ui/AppLoader.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppSelect from '@/components/ui/AppSelect.vue'
import type { SelectOption } from '@/components/ui/AppSelect.vue'
import AppTable from '@/components/ui/AppTable.vue'
import type { TableColumn } from '@/components/ui/table'
import { DAY_OPTIONS } from '@/services/mock-data'
import { operationsService } from '@/services/operations.service'
import type { ScheduleConflict, ScheduleRow, TeachingAssignment } from '@/types'

const { t } = useI18n()

const loading = ref(true)
const saving = ref(false)
const error = ref<string | null>(null)
const conflicts = ref<ScheduleConflict[]>([])
const success = ref<string | null>(null)

const assignmentOptions = ref<SelectOption[]>([])
const schedules = ref<ScheduleRow[]>([])

const form = ref({
  assignmentId: 0,
  dayOfWeek: 1,
  startTime: '09:00',
  endTime: '10:30',
  classroom: '',
})

const dayOptions = computed<SelectOption[]>(() =>
  DAY_OPTIONS.map((d) => ({ value: d.value, label: t(`days.${d.value}`) })),
)

const columns = computed<TableColumn<ScheduleRow>[]>(() => [
  { key: 'dayOfWeek', label: t('common.day'), sortable: true },
  { key: 'time', label: t('common.time'), sortable: true },
  { key: 'subjectName', label: t('common.subject'), sortable: true },
  { key: 'groupName', label: t('common.group'), sortable: true },
  { key: 'teacherName', label: t('common.teacher'), sortable: true },
  { key: 'classroom', label: t('common.classroom'), sortable: true },
])

async function load() {
  loading.value = true
  try {
    const [assignments, schedulePage] = await Promise.all([
      operationsService.listAssignments(),
      operationsService.listSchedules(),
    ])
    assignmentOptions.value = assignments.results.map((a: TeachingAssignment) => ({
      value: a.id,
      label: `${a.subjectCode} · ${a.groupName} · ${a.teacherName}`,
    }))
    schedules.value = schedulePage.results
  } finally {
    loading.value = false
  }
}

onMounted(load)

async function submit() {
  saving.value = true
  error.value = null
  success.value = null
  conflicts.value = []
  try {
    const row = await operationsService.placeClass({
      assignmentId: Number(form.value.assignmentId),
      dayOfWeek: Number(form.value.dayOfWeek),
      startTime: form.value.startTime,
      endTime: form.value.endTime,
      classroom: form.value.classroom,
    })
    success.value = t('pages.buildSchedule.success', {
      subject: row.subjectName,
      day: row.dayOfWeek,
      time: row.time,
      classroom: row.classroom,
    })
    form.value.classroom = ''
    const page = await operationsService.listSchedules()
    schedules.value = page.results
  } catch (e) {
    const err = e as Error & { conflicts?: ScheduleConflict[] }
    error.value = err.message || t('pages.buildSchedule.failed')
    conflicts.value = err.conflicts || []
  } finally {
    saving.value = false
  }
}
</script>

<template>
  <div>
    <AppPageHeader
      :title="t('pages.buildSchedule.title')"
      :description="t('pages.buildSchedule.description')"
      :breadcrumbs="[{ label: t('nav.academicOperations') }, { label: t('nav.buildSchedule') }]"
    />

    <AppLoader v-if="loading" />

    <div v-else class="grid items-start gap-5 xl:grid-cols-5">
      <AppCard
        class="xl:col-span-2"
        :title="t('pages.buildSchedule.formTitle')"
        :subtitle="t('pages.buildSchedule.formSubtitle')"
      >
        <AppFormStack>
          <AppSelect
            :model-value="form.assignmentId"
            :label="t('pages.buildSchedule.assignment')"
            :options="assignmentOptions"
            :placeholder="t('pages.buildSchedule.selectAssignment')"
            @update:model-value="form.assignmentId = Number($event)"
          />
          <AppSelect
            :model-value="form.dayOfWeek"
            :label="t('pages.buildSchedule.dayOfWeek')"
            :options="dayOptions"
            @update:model-value="form.dayOfWeek = Number($event)"
          />
          <div class="grid grid-cols-2 gap-4">
            <AppInput
              v-model="form.startTime"
              :label="t('pages.buildSchedule.startTime')"
              type="time"
            />
            <AppInput v-model="form.endTime" :label="t('pages.buildSchedule.endTime')" type="time" />
          </div>
          <AppInput
            v-model="form.classroom"
            :label="t('common.classroom')"
            placeholder="A-301"
          />

          <div
            v-if="conflicts.length"
            class="rounded-xl border border-amber-200 bg-amber-50 px-3.5 py-3 text-sm text-amber-900"
          >
            <p class="font-medium">{{ t('pages.buildSchedule.conflicts') }}</p>
            <ul class="mt-2 space-y-1.5">
              <li v-for="(c, idx) in conflicts" :key="`${c.type}-${idx}`">
                <span class="text-xs font-semibold tracking-wide uppercase">{{ c.type }}</span>
                — {{ c.message }} ({{ c.subjectName }} · {{ c.groupName }} · {{ c.time }})
              </li>
            </ul>
          </div>

          <p v-else-if="error" class="text-sm text-red-600">{{ error }}</p>
          <p v-if="success" class="text-sm text-emerald-700">{{ success }}</p>

          <div class="pt-1">
            <AppButton
              class="w-full"
              :label="t('pages.buildSchedule.submit')"
              :loading="saving"
              @click="submit"
            />
          </div>
        </AppFormStack>
      </AppCard>

      <AppCard
        class="xl:col-span-3"
        :title="t('pages.buildSchedule.listTitle')"
        :subtitle="t('pages.buildSchedule.listSubtitle')"
        flush
      >
        <AppTable embedded :columns="columns" :rows="schedules" />
      </AppCard>
    </div>
  </div>
</template>
