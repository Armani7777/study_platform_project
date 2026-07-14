<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRoute } from 'vue-router'
import { storeToRefs } from 'pinia'
import { navigationForRole } from '@/app/navigation'
import { useAuthStore } from '@/stores/auth.store'
import { useUiStore } from '@/stores/ui.store'

const { t } = useI18n()
const route = useRoute()
const ui = useUiStore()
const auth = useAuthStore()
const { sidebarCollapsed } = storeToRefs(ui)
const { user } = storeToRefs(auth)

const sections = computed(() => navigationForRole(user.value?.role || 'administrator'))

const roleLabel = computed(() => {
  const role = user.value?.role
  if (!role) return t('roles.guest')
  return t(`roles.${role}`)
})

const widthClass = computed(() =>
  sidebarCollapsed.value ? 'w-[var(--app-sidebar-collapsed)]' : 'w-[var(--app-sidebar-width)]',
)

function isActive(path?: string) {
  if (!path) return false
  return route.path === path || route.path.startsWith(`${path}/`)
}
</script>

<template>
  <aside
    :class="[
      'sticky top-0 flex h-screen shrink-0 flex-col border-r border-surface-200 bg-white transition-[width] duration-200',
      widthClass,
    ]"
  >
    <div class="flex h-[var(--app-topbar-height)] items-center gap-3 border-b border-surface-100 px-4">
      <div class="flex h-9 w-9 items-center justify-center rounded-xl bg-brand-600 text-sm font-bold text-white">
        SP
      </div>
      <div v-if="!sidebarCollapsed" class="min-w-0">
        <p class="truncate text-sm font-semibold text-surface-900">{{ t('app.name') }}</p>
        <p class="truncate text-xs text-surface-500">{{ roleLabel }}</p>
      </div>
    </div>

    <nav class="flex-1 overflow-y-auto px-3 py-4">
      <div v-for="section in sections" :key="section.labelKey" class="mb-5">
        <p
          v-if="!sidebarCollapsed"
          class="mb-2 px-2 text-[11px] font-semibold uppercase tracking-wider text-surface-400"
        >
          {{ t(section.labelKey) }}
        </p>
        <div class="space-y-1">
          <RouterLink
            v-for="item in section.items"
            :key="item.labelKey"
            :to="item.to || '/'"
            :title="t(item.labelKey)"
            :class="[
              'flex items-center gap-3 rounded-xl px-3 py-2 text-sm transition',
              isActive(item.to)
                ? 'bg-brand-50 font-medium text-brand-700'
                : 'text-surface-600 hover:bg-surface-50 hover:text-surface-900',
              sidebarCollapsed ? 'justify-center' : '',
            ]"
          >
            <i :class="[item.icon, 'text-base']" />
            <span v-if="!sidebarCollapsed" class="truncate">{{ t(item.labelKey) }}</span>
          </RouterLink>
        </div>
      </div>
    </nav>
  </aside>
</template>
