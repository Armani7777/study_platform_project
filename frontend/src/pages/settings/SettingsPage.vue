<script setup lang="ts">
import { ref } from 'vue'
import AppButton from '@/components/ui/AppButton.vue'
import AppCard from '@/components/ui/AppCard.vue'
import AppInput from '@/components/ui/AppInput.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'

const displayName = ref('Alex Admin')
const language = ref('en')
const apiBaseUrl = import.meta.env.VITE_API_BASE_URL
const useMock = import.meta.env.VITE_USE_MOCK
</script>

<template>
  <div>
    <AppPageHeader
      title="Settings"
      description="Workspace preferences. Organization-level policies will live here later."
      :breadcrumbs="[{ label: 'System' }, { label: 'Settings' }]"
    />

    <div class="grid gap-4 lg:grid-cols-2">
      <AppCard title="Profile" subtitle="How your account appears in the admin">
        <div class="space-y-4">
          <AppInput v-model="displayName" label="Display name" />
          <label class="flex flex-col gap-1.5">
            <span class="text-sm font-medium text-surface-700">Language</span>
            <select
              v-model="language"
              class="h-10 rounded-xl border border-surface-200 bg-white px-3 text-sm outline-none focus:border-brand-500"
            >
              <option value="en">English</option>
              <option value="ru">Russian</option>
              <option value="kk">Kazakh</option>
            </select>
          </label>
          <AppButton label="Save preferences" />
        </div>
      </AppCard>

      <AppCard title="API connection" subtitle="Frontend → Django REST">
        <dl class="space-y-3 text-sm">
          <div class="flex justify-between gap-4">
            <dt class="text-surface-500">Base URL</dt>
            <dd class="font-mono text-surface-800">{{ apiBaseUrl }}</dd>
          </div>
          <div class="flex justify-between gap-4">
            <dt class="text-surface-500">Mock mode</dt>
            <dd class="font-medium text-surface-800">{{ useMock }}</dd>
          </div>
        </dl>
        <p class="mt-4 text-sm text-surface-500">
          Set <code>VITE_USE_MOCK=false</code> after DRF endpoints are ready.
        </p>
      </AppCard>
    </div>
  </div>
</template>
