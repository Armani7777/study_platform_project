import type { AuthUser } from '@/types'
import { useMock } from '@/services/http'
import { mockUser } from '@/services/mock-data'
import { apiClient } from '@/services/http'

export interface LoginPayload {
  email: string
  password: string
}

export async function login(payload: LoginPayload): Promise<{ token: string; user: AuthUser }> {
  if (useMock()) {
    await delay(400)
    if (!payload.email || !payload.password) {
      throw new Error('Email and password are required')
    }
    return { token: 'mock-jwt-token', user: { ...mockUser, email: payload.email } }
  }
  const { data } = await apiClient.post<{ token: string; user: AuthUser }>('/auth/login/', payload)
  return data
}

export async function fetchCurrentUser(): Promise<AuthUser> {
  if (useMock()) {
    await delay(200)
    const raw = localStorage.getItem('auth_user')
    return raw ? (JSON.parse(raw) as AuthUser) : mockUser
  }
  const { data } = await apiClient.get<AuthUser>('/auth/me/')
  return data
}

function delay(ms: number) {
  return new Promise((resolve) => setTimeout(resolve, ms))
}
