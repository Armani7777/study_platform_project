<script setup lang="ts">
import { computed, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { storeToRefs } from 'pinia'
import AppButton from '@/components/ui/AppButton.vue'
import AppCard from '@/components/ui/AppCard.vue'
import AppFormStack from '@/components/ui/AppFormStack.vue'
import AppInput from '@/components/ui/AppInput.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppSelect from '@/components/ui/AppSelect.vue'
import type { AppLocale } from '@/i18n'
import { useUiStore } from '@/stores/ui.store'

const { t } = useI18n()
const ui = useUiStore()
const { locale } = storeToRefs(ui)

const displayName = ref('Alex Admin')
const saved = ref(false)
const apiBaseUrl = import.meta.env.VITE_API_BASE_URL
const useMock = import.meta.env.VITE_USE_MOCK

const languageOptions = computed(() => [
  { value: 'en', label: t('settings.languageEn') },
  { value: 'ru', label: t('settings.languageRu') },
])

function savePreferences() {
  ui.setLocale(locale.value as AppLocale)
  saved.value = true
  window.setTimeout(() => {
    saved.value = false
  }, 2000)
}
</script>

<template>
  <div>
    <AppPageHeader
      :title="t('settings.title')"
      :description="t('settings.description')"
      :breadcrumbs="[{ label: t('nav.system') }, { label: t('nav.settings') }]"
    />

    <div class="grid gap-4 lg:grid-cols-2">
      <AppCard :title="t('settings.profile')" :subtitle="t('settings.profileSubtitle')">
        <AppFormStack>
          <AppInput v-model="displayName" :label="t('settings.displayName')" />
          <AppSelect
            :model-value="locale"
            :label="t('settings.language')"
            :options="languageOptions"
            @update:model-value="(value) => ui.setLocale(value as AppLocale)"
          />
          <div class="flex items-center gap-3 pt-1">
            <AppButton :label="t('settings.savePreferences')" @click="savePreferences" />
            <p v-if="saved" class="text-sm text-brand-700">{{ t('settings.saved') }}</p>
          </div>
        </AppFormStack>
      </AppCard>

      <AppCard :title="t('settings.apiTitle')" :subtitle="t('settings.apiSubtitle')">
        <dl class="space-y-3 text-sm">
          <div class="flex justify-between gap-4">
            <dt class="text-surface-500">{{ t('settings.baseUrl') }}</dt>
            <dd class="font-mono text-surface-800">{{ apiBaseUrl }}</dd>
          </div>
          <div class="flex justify-between gap-4">
            <dt class="text-surface-500">{{ t('settings.mockMode') }}</dt>
            <dd class="font-medium text-surface-800">{{ useMock }}</dd>
          </div>
        </dl>
        <p class="mt-4 text-sm text-surface-500">
          {{ t('settings.mockHint', { flag: 'VITE_USE_MOCK=false' }) }}
        </p>
      </AppCard>
    </div>
  </div>
</template>
