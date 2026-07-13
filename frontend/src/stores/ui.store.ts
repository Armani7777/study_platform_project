import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { University } from '@/types'
import { mockUniversities } from '@/services/mock-data'

export const useUiStore = defineStore('ui', () => {
  const sidebarCollapsed = ref(false)
  const universities = ref<University[]>(mockUniversities)
  const activeUniversityId = ref<number | null>(mockUniversities[0]?.id ?? null)

  function toggleSidebar() {
    sidebarCollapsed.value = !sidebarCollapsed.value
  }

  function setActiveUniversity(id: number | null) {
    activeUniversityId.value = id
  }

  return {
    sidebarCollapsed,
    universities,
    activeUniversityId,
    toggleSidebar,
    setActiveUniversity,
  }
})
