<script setup lang="ts">
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import AppButton from '@/components/ui/AppButton.vue'
import AppCard from '@/components/ui/AppCard.vue'
import AppInput from '@/components/ui/AppInput.vue'
import { useAuthStore } from '@/stores/auth.store'

const auth = useAuthStore()
const router = useRouter()
const route = useRoute()

const email = ref('admin@university.edu')
const password = ref('admin123')

async function submit() {
  await auth.login(email.value, password.value)
  const redirect = typeof route.query.redirect === 'string' ? route.query.redirect : '/dashboard'
  await router.replace(redirect)
}
</script>

<template>
  <div class="relative flex min-h-screen items-center justify-center overflow-hidden bg-surface-50 px-4">
    <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_top_left,_#dbeafe_0%,_transparent_40%),radial-gradient(circle_at_bottom_right,_#e2e8f0_0%,_transparent_35%)]" />
    <AppCard class="relative z-10 w-full max-w-md" title="Sign in" subtitle="University Management System" :padding="true">
      <form class="space-y-4" @submit.prevent="submit">
        <AppInput v-model="email" label="Email" type="email" placeholder="you@university.edu" />
        <AppInput v-model="password" label="Password" type="password" placeholder="••••••••" />
        <p v-if="auth.error" class="text-sm text-red-600">{{ auth.error }}</p>
        <AppButton class="w-full" label="Continue" type="submit" :loading="auth.loading" />
        <p class="text-center text-xs text-surface-500">
          Mock auth is enabled. Use any password while <code>VITE_USE_MOCK=true</code>.
        </p>
      </form>
    </AppCard>
  </div>
</template>
