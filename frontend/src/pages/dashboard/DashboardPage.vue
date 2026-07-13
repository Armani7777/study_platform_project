<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import AppCard from '@/components/ui/AppCard.vue'
import AppLoader from '@/components/ui/AppLoader.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import { dashboardService } from '@/services/catalog.service'
import type { ActivityItem, DashboardStats } from '@/types'

const loading = ref(true)
const stats = ref<DashboardStats | null>(null)
const activity = ref<ActivityItem[]>([])

const cards = computed(() => {
  if (!stats.value) return []
  return [
    { label: 'Students', value: stats.value.students, icon: 'pi pi-users', tone: 'bg-blue-50 text-blue-700' },
    { label: 'Teachers', value: stats.value.teachers, icon: 'pi pi-user', tone: 'bg-emerald-50 text-emerald-700' },
    { label: 'Subjects', value: stats.value.subjects, icon: 'pi pi-bookmark', tone: 'bg-amber-50 text-amber-700' },
    { label: 'Groups', value: stats.value.groups, icon: 'pi pi-id-card', tone: 'bg-violet-50 text-violet-700' },
    { label: 'Semesters', value: stats.value.semesters, icon: 'pi pi-calendar', tone: 'bg-slate-100 text-slate-700' },
  ]
})

const chartBars = [
  { label: 'Mon', value: 42 },
  { label: 'Tue', value: 58 },
  { label: 'Wed', value: 35 },
  { label: 'Thu', value: 64 },
  { label: 'Fri', value: 51 },
  { label: 'Sat', value: 18 },
]

onMounted(async () => {
  const [s, a] = await Promise.all([dashboardService.stats(), dashboardService.activity()])
  stats.value = s
  activity.value = a
  loading.value = false
})

function formatDate(value: string) {
  return new Intl.DateTimeFormat('en', {
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  }).format(new Date(value))
}
</script>

<template>
  <div>
    <AppPageHeader
      title="Dashboard"
      description="Overview of the academic process across the selected university."
      :breadcrumbs="[{ label: 'Home' }, { label: 'Dashboard' }]"
    />

    <AppLoader v-if="loading" />

    <template v-else>
      <div class="grid gap-4 sm:grid-cols-2 xl:grid-cols-5">
        <article
          v-for="card in cards"
          :key="card.label"
          class="rounded-2xl border border-surface-200 bg-white p-4 shadow-(--shadow-app)"
        >
          <div class="flex items-center justify-between">
            <p class="text-sm text-surface-500">{{ card.label }}</p>
            <span :class="['flex h-9 w-9 items-center justify-center rounded-xl', card.tone]">
              <i :class="card.icon" />
            </span>
          </div>
          <p class="mt-3 text-3xl font-semibold tracking-tight text-surface-900">
            {{ card.value.toLocaleString() }}
          </p>
        </article>
      </div>

      <div class="mt-6 grid gap-4 xl:grid-cols-5">
        <AppCard class="xl:col-span-3" title="Weekly teaching load" subtitle="Mock chart for portfolio presentation">
          <div class="flex h-52 items-end gap-3">
            <div
              v-for="bar in chartBars"
              :key="bar.label"
              class="flex flex-1 flex-col items-center gap-2"
            >
              <div
                class="w-full rounded-t-xl bg-brand-500/90"
                :style="{ height: `${bar.value}%` }"
              />
              <span class="text-xs text-surface-500">{{ bar.label }}</span>
            </div>
          </div>
        </AppCard>

        <AppCard class="xl:col-span-2" title="Recent activity" subtitle="Latest academic events" :padding="false">
          <ul class="divide-y divide-surface-100">
            <li v-for="item in activity" :key="item.id" class="px-5 py-4">
              <p class="text-sm font-medium text-surface-900">{{ item.title }}</p>
              <p class="mt-0.5 text-sm text-surface-500">{{ item.description }}</p>
              <p class="mt-2 text-xs text-surface-400">{{ formatDate(item.at) }}</p>
            </li>
          </ul>
        </AppCard>
      </div>
    </template>
  </div>
</template>
