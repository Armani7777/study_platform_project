import { defineStore } from 'pinia'
import { computed, ref } from 'vue'
import type { AuthUser, UserRole } from '@/types'
import * as authService from '@/services/auth.service'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<AuthUser | null>(readUser())
  const token = ref<string | null>(localStorage.getItem('access_token'))
  const refreshToken = ref<string | null>(localStorage.getItem('refresh_token'))
  const loading = ref(false)
  const error = ref<string | null>(null)

  const isAuthenticated = computed(() => Boolean(token.value))
  const role = computed<UserRole | null>(() => user.value?.role ?? null)
  const universityLabel = computed(() => {
    if (!user.value) return null
    if (user.value.role === 'administrator' && !user.value.universityId) {
      return 'All universities'
    }
    return user.value.universityName || null
  })

  async function login(email: string, password: string) {
    loading.value = true
    error.value = null
    try {
      const result = await authService.login({ email, password })
      token.value = result.token
      refreshToken.value = result.refresh || null
      user.value = result.user
      localStorage.setItem('access_token', result.token)
      localStorage.setItem('auth_user', JSON.stringify(result.user))
      if (result.refresh) {
        localStorage.setItem('refresh_token', result.refresh)
      } else {
        localStorage.removeItem('refresh_token')
      }
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Login failed'
      throw e
    } finally {
      loading.value = false
    }
  }

  async function hydrate() {
    if (!token.value) return
    try {
      const me = await authService.fetchCurrentUser()
      user.value = me
      localStorage.setItem('auth_user', JSON.stringify(me))
    } catch {
      logout()
    }
  }

  function logout() {
    token.value = null
    refreshToken.value = null
    user.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    localStorage.removeItem('auth_user')
  }

  return {
    user,
    token,
    refreshToken,
    loading,
    error,
    isAuthenticated,
    role,
    universityLabel,
    login,
    logout,
    hydrate,
  }
})

function readUser(): AuthUser | null {
  const raw = localStorage.getItem('auth_user')
  if (!raw) return null
  try {
    return JSON.parse(raw) as AuthUser
  } catch {
    return null
  }
}
