<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import AppButton from '@/components/ui/AppButton.vue'
import AppCard from '@/components/ui/AppCard.vue'
import AppInput from '@/components/ui/AppInput.vue'
import { useMock } from '@/services/http'
import { useAuthStore } from '@/stores/auth.store'

const auth = useAuthStore()
const router = useRouter()
const route = useRoute()

const email = ref('admin@university.edu')
const password = ref(useMock() ? 'admin123' : 'admin123')

const demos = computed(() =>
  useMock()
    ? [
        { label: 'Administrator', email: 'admin@university.edu', password: 'admin123' },
        { label: 'Teacher', email: 'john.smith@uni.edu', password: 'teacher123' },
        { label: 'Student', email: 'amina@student.edu', password: 'student123' },
      ]
    : [
        { label: 'Administrator', email: 'admin@university.edu', password: 'admin123' },
        { label: 'Teacher', email: 'john.smith@uni.edu', password: 'teacher123' },
        { label: 'Student', email: 'amina@student.edu', password: 'student123' },
      ],
)

async function submit() {
  await auth.login(email.value, password.value)
  const redirect = typeof route.query.redirect === 'string' ? route.query.redirect : '/dashboard'
  await router.replace(redirect)
}

function useDemo(demo: { email: string; password: string }) {
  email.value = demo.email
  password.value = demo.password
}
</script>

<template>
  <div class="relative flex min-h-screen items-center justify-center overflow-hidden bg-surface-50 px-4">
    <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_top_left,_#dbeafe_0%,_transparent_40%),radial-gradient(circle_at_bottom_right,_#e2e8f0_0%,_transparent_35%)]" />
    <AppCard
      class="relative z-10 w-full max-w-md"
      title="Sign in"
      subtitle="Enter as administrator, teacher, or student"
      :padding="true"
    >
      <form class="space-y-4" @submit.prevent="submit">
        <AppInput v-model="email" label="Email" type="email" placeholder="you@university.edu" />
        <AppInput v-model="password" label="Password" type="password" placeholder="••••••••" />
        <p v-if="auth.error" class="text-sm text-red-600">{{ auth.error }}</p>
        <AppButton class="w-full" label="Continue" type="submit" :loading="auth.loading" />

        <div class="rounded-xl border border-surface-200 bg-surface-50 p-3">
          <p class="mb-2 text-xs font-medium uppercase tracking-wide text-surface-500">
            Enter as
          </p>
          <div class="flex flex-wrap gap-2">
            <AppButton
              v-for="demo in demos"
              :key="demo.email"
              size="sm"
              variant="secondary"
              :label="demo.label"
              type="button"
              @click="useDemo(demo)"
            />
          </div>
          <p class="mt-3 text-xs text-surface-500">
            <template v-if="useMock()">
              Mock mode: role is inferred from email. Any password works.
            </template>
            <template v-else>
              Use seeded accounts from <code>seed_demo_accounts</code>.
            </template>
          </p>
        </div>
      </form>
    </AppCard>
  </div>
</template>
