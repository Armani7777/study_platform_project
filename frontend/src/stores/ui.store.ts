import { defineStore } from 'pinia'
import { ref } from 'vue'
import { isAppLocale, readStoredLocale, setAppLocale, type AppLocale } from '@/i18n'
import type { University } from '@/types'
import { mockUniversities } from '@/services/mock-data'

export const useUiStore = defineStore('ui', () => {
  const sidebarCollapsed = ref(false)
  const universities = ref<University[]>(mockUniversities)
  const activeUniversityId = ref<number | null>(mockUniversities[0]?.id ?? null)
  const locale = ref<AppLocale>(readStoredLocale())

  function toggleSidebar() {
    sidebarCollapsed.value = !sidebarCollapsed.value
  }

  function setActiveUniversity(id: number | null) {
    activeUniversityId.value = id
  }

  function setLocale(next: AppLocale) {
    if (!isAppLocale(next)) return
    locale.value = next
    setAppLocale(next)
  }

  return {
    sidebarCollapsed,
    universities,
    activeUniversityId,
    locale,
    toggleSidebar,
    setActiveUniversity,
    setLocale,
  }
})
