<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { useRouter } from 'vue-router'
import { storeToRefs } from 'pinia'
import AppButton from '@/components/ui/AppButton.vue'
import type { AppLocale } from '@/i18n'
import { useAuthStore } from '@/stores/auth.store'
import { useUiStore } from '@/stores/ui.store'

const { t } = useI18n()
const router = useRouter()
const auth = useAuthStore()
const ui = useUiStore()
const { user } = storeToRefs(auth)
const { universities, activeUniversityId, locale } = storeToRefs(ui)

function onLocaleChange(event: Event) {
  ui.setLocale((event.target as HTMLSelectElement).value as AppLocale)
}

function logout() {
  auth.logout()
  router.push({ name: 'login' })
}
</script>

<template>
  <header class="sticky top-0 z-20 flex h-[var(--app-topbar-height)] items-center justify-between gap-4 border-b border-surface-200 bg-white/90 px-4 backdrop-blur">
    <div class="flex items-center gap-2">
      <AppButton icon="pi pi-bars" variant="ghost" size="sm" @click="ui.toggleSidebar()" />
      <div class="hidden items-center gap-2 sm:flex">
        <label class="text-xs font-medium uppercase tracking-wide text-surface-400">
          {{ t('app.university') }}
        </label>
        <select
          class="h-9 rounded-xl border border-surface-200 bg-white px-3 text-sm text-surface-800 outline-none focus:border-brand-500"
          :value="activeUniversityId ?? ''"
          @change="ui.setActiveUniversity(Number(($event.target as HTMLSelectElement).value))"
        >
          <option v-for="uni in universities" :key="uni.id" :value="uni.id">
            {{ uni.name }}
          </option>
        </select>
      </div>
    </div>

    <div class="flex items-center gap-3">
      <select
        class="h-9 rounded-xl border border-surface-200 bg-white px-3 text-sm text-surface-800 outline-none focus:border-brand-500"
        :value="locale"
        :aria-label="t('settings.language')"
        @change="onLocaleChange"
      >
        <option value="en">EN</option>
        <option value="ru">RU</option>
      </select>
      <div class="hidden text-right sm:block">
        <p class="text-sm font-medium text-surface-800">{{ user?.fullName }}</p>
        <p class="text-xs capitalize text-surface-500">
          {{ user?.role }}
          <span v-if="auth.universityLabel"> · {{ auth.universityLabel }}</span>
        </p>
      </div>
      <AppButton :label="t('app.logout')" variant="secondary" size="sm" @click="logout" />
    </div>
  </header>
</template>
