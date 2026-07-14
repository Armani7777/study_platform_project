import type { AuthUser } from '@/types'
import { useMock } from '@/services/http'
import { mockStudents, mockTeachers } from '@/services/mock-data'
import { apiClient } from '@/services/http'

export interface LoginPayload {
  email: string
  password: string
}

export interface LoginResult {
  token: string
  refresh?: string
  user: AuthUser
}

function resolveMockUser(email: string): AuthUser {
  const normalized = email.trim().toLowerCase()

  if (normalized.includes('teacher') || mockTeachers.some((t) => t.email.toLowerCase() === normalized)) {
    const teacher =
      mockTeachers.find((t) => t.email.toLowerCase() === normalized) || mockTeachers[0]
    return {
      id: teacher.id,
      email: email.trim(),
      fullName: teacher.fullName,
      role: 'teacher',
      universityId: 1,
      universityName: teacher.universityName,
      teacherId: teacher.id,
      studentId: null,
      administratorId: null,
    }
  }

  if (
    normalized.includes('student') ||
    mockStudents.some((s) => s.email.toLowerCase() === normalized)
  ) {
    const student =
      mockStudents.find((s) => s.email.toLowerCase() === normalized) || mockStudents[0]
    return {
      id: student.id,
      email: email.trim(),
      fullName: student.fullName,
      role: 'student',
      universityId: 1,
      universityName: 'NTU',
      teacherId: null,
      studentId: student.id,
      administratorId: null,
    }
  }

  return {
    id: 1,
    email: email.trim(),
    fullName: 'Alex Admin',
    role: 'administrator',
    universityId: 1,
    universityName: 'NTU',
    administratorId: 1,
    teacherId: null,
    studentId: null,
  }
}

function parseLoginError(error: unknown): Error {
  if (typeof error === 'object' && error !== null && 'response' in error) {
    const data = (error as { response?: { data?: { detail?: string | string[] } } }).response?.data
    if (typeof data?.detail === 'string') return new Error(data.detail)
    if (Array.isArray(data?.detail)) return new Error(data.detail.join(' '))
  }
  return error instanceof Error ? error : new Error('Login failed')
}

export async function login(payload: LoginPayload): Promise<LoginResult> {
  if (useMock()) {
    await delay(350)
    if (!payload.email || !payload.password) {
      throw new Error('Email and password are required')
    }
    return { token: 'mock-jwt-token', refresh: 'mock-refresh-token', user: resolveMockUser(payload.email) }
  }

  try {
    const { data } = await apiClient.post<{
      token?: string
      access: string
      refresh: string
      user: AuthUser
    }>('/auth/login/', payload)
    return {
      token: data.token || data.access,
      refresh: data.refresh,
      user: data.user,
    }
  } catch (e) {
    throw parseLoginError(e)
  }
}

export async function fetchCurrentUser(): Promise<AuthUser> {
  if (useMock()) {
    await delay(150)
    const raw = localStorage.getItem('auth_user')
    return raw ? (JSON.parse(raw) as AuthUser) : resolveMockUser('admin@university.edu')
  }
  const { data } = await apiClient.get<AuthUser>('/auth/me/')
  return data
}

function delay(ms: number) {
  return new Promise((resolve) => setTimeout(resolve, ms))
}
