<script setup lang="ts">
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { storeToRefs } from 'pinia'
import AppButton from '@/components/ui/AppButton.vue'
import { useAuthStore } from '@/stores/auth.store'
import { useUiStore } from '@/stores/ui.store'

const router = useRouter()
const auth = useAuthStore()
const ui = useUiStore()
const { user } = storeToRefs(auth)
const { universities, activeUniversityId } = storeToRefs(ui)

const activeUniversity = computed(
  () => universities.value.find((u) => u.id === activeUniversityId.value) ?? null,
)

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
        <label class="text-xs font-medium uppercase tracking-wide text-surface-400">University</label>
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
      <div class="hidden text-right sm:block">
        <p class="text-sm font-medium text-surface-800">{{ user?.fullName }}</p>
        <p class="text-xs text-surface-500">{{ activeUniversity?.code || '—' }}</p>
      </div>
      <AppButton label="Log out" variant="secondary" size="sm" @click="logout" />
    </div>
  </header>
</template>
