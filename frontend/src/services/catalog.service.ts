import type {
  AcademicYear,
  ActivityItem,
  Curriculum,
  DashboardStats,
  EducationalProgram,
  Faculty,
  GradeRow,
  Paginated,
  ScheduleRow,
  Semester,
  Student,
  StudentGroup,
  Subject,
  Teacher,
  University,
} from '@/types'
import { useMock } from '@/services/http'
import { apiClient } from '@/services/http'
import {
  mockAcademicYears,
  mockActivity,
  mockCurricula,
  mockDashboardStats,
  mockFaculties,
  mockGrades,
  mockGroups,
  mockPrograms,
  mockSchedule,
  mockSemesters,
  mockStudents,
  mockSubjects,
  mockTeachers,
  mockUniversities,
} from '@/services/mock-data'

function pageOf<T>(items: T[], search = '', keys: (keyof T)[] = []): Paginated<T> {
  const q = search.trim().toLowerCase()
  const filtered = q
    ? items.filter((item) =>
        keys.some((key) => String(item[key] ?? '').toLowerCase().includes(q)),
      )
    : items
  return { count: filtered.length, results: filtered }
}

async function mockGet<T>(factory: () => T, ms = 250): Promise<T> {
  await new Promise((r) => setTimeout(r, ms))
  return factory()
}

export const universityService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockUniversities, search, ['name', 'code']))
      : apiClient.get<Paginated<University>>('/universities/', { params: { search } }).then((r) => r.data),
}

export const facultyService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockFaculties, search, ['name', 'code', 'universityName']))
      : apiClient.get<Paginated<Faculty>>('/faculties/', { params: { search } }).then((r) => r.data),
}

export const programService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockPrograms, search, ['name', 'code', 'facultyName']))
      : apiClient.get<Paginated<EducationalProgram>>('/educational-programs/', { params: { search } }).then((r) => r.data),
}

export const curriculumService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockCurricula, search, ['name', 'programName']))
      : apiClient.get<Paginated<Curriculum>>('/curricula/', { params: { search } }).then((r) => r.data),
}

export const subjectService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockSubjects, search, ['name', 'code']))
      : apiClient.get<Paginated<Subject>>('/subjects/', { params: { search } }).then((r) => r.data),
}

export const academicYearService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockAcademicYears, search, ['name']))
      : apiClient.get<Paginated<AcademicYear>>('/academic-years/', { params: { search } }).then((r) => r.data),
}

export const semesterService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockSemesters, search, ['academicYearName', 'semesterType']))
      : apiClient.get<Paginated<Semester>>('/semesters/', { params: { search } }).then((r) => r.data),
}

export const groupService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockGroups, search, ['name', 'programName']))
      : apiClient.get<Paginated<StudentGroup>>('/groups/', { params: { search } }).then((r) => r.data),
}

export const studentService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockStudents, search, ['fullName', 'email', 'groupName']))
      : apiClient.get<Paginated<Student>>('/students/', { params: { search } }).then((r) => r.data),
}

export const teacherService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockTeachers, search, ['fullName', 'email', 'universityName']))
      : apiClient.get<Paginated<Teacher>>('/teachers/', { params: { search } }).then((r) => r.data),
}

export const scheduleService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockSchedule, search, ['subjectName', 'groupName', 'teacherName']))
      : apiClient.get<Paginated<ScheduleRow>>('/schedules/', { params: { search } }).then((r) => r.data),
}

export const gradeService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockGrades, search, ['studentName', 'subjectName', 'letterGrade']))
      : apiClient.get<Paginated<GradeRow>>('/grades/', { params: { search } }).then((r) => r.data),
}

export const dashboardService = {
  stats: () =>
    useMock()
      ? mockGet(() => mockDashboardStats)
      : apiClient.get<DashboardStats>('/dashboard/stats/').then((r) => r.data),
  activity: () =>
    useMock()
      ? mockGet(() => mockActivity)
      : apiClient.get<ActivityItem[]>('/dashboard/activity/').then((r) => r.data),
}
