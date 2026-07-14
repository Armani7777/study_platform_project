import type {
  AcademicYear,
  ActivityItem,
  Curriculum,
  DashboardStats,
  EducationalProgram,
  EducationalProgramWrite,
  Faculty,
  FacultyWrite,
  GradeRow,
  Paginated,
  ScheduleRow,
  Semester,
  Student,
  StudentGroup,
  Subject,
  SubjectWrite,
  Teacher,
  University,
  UniversityWrite,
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
  nextMockId,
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

function removeById<T extends { id: number }>(items: T[], id: number) {
  const index = items.findIndex((item) => item.id === id)
  if (index === -1) throw new Error('Record not found')
  items.splice(index, 1)
}

export const universityService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockUniversities, search, ['name', 'code']))
      : apiClient.get<Paginated<University>>('/universities/', { params: { search } }).then((r) => r.data),

  create: (payload: UniversityWrite) =>
    useMock()
      ? mockGet(() => {
          const row: University = {
            id: nextMockId(),
            name: payload.name.trim(),
            code: payload.code.trim().toUpperCase(),
            createdAt: new Date().toISOString().slice(0, 10),
          }
          mockUniversities.unshift(row)
          return row
        })
      : apiClient.post<University>('/universities/', payload).then((r) => r.data),

  update: (id: number, payload: UniversityWrite) =>
    useMock()
      ? mockGet(() => {
          const row = mockUniversities.find((item) => item.id === id)
          if (!row) throw new Error('University not found')
          row.name = payload.name.trim()
          row.code = payload.code.trim().toUpperCase()
          return { ...row }
        })
      : apiClient.patch<University>(`/universities/${id}/`, payload).then((r) => r.data),

  remove: (id: number) =>
    useMock()
      ? mockGet(() => {
          removeById(mockUniversities, id)
        })
      : apiClient.delete(`/universities/${id}/`).then(() => undefined),
}

export const facultyService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockFaculties, search, ['name', 'code', 'universityName']))
      : apiClient.get<Paginated<Faculty>>('/faculties/', { params: { search } }).then((r) => r.data),

  create: (payload: FacultyWrite) =>
    useMock()
      ? mockGet(() => {
          const university = mockUniversities.find((item) => item.id === payload.universityId)
          if (!university) throw new Error('University not found')
          const row: Faculty = {
            id: nextMockId(),
            universityId: payload.universityId,
            universityName: university.code,
            name: payload.name.trim(),
            code: payload.code.trim().toUpperCase(),
          }
          mockFaculties.unshift(row)
          return row
        })
      : apiClient.post<Faculty>('/faculties/', payload).then((r) => r.data),

  update: (id: number, payload: FacultyWrite) =>
    useMock()
      ? mockGet(() => {
          const row = mockFaculties.find((item) => item.id === id)
          if (!row) throw new Error('Faculty not found')
          const university = mockUniversities.find((item) => item.id === payload.universityId)
          if (!university) throw new Error('University not found')
          row.universityId = payload.universityId
          row.universityName = university.code
          row.name = payload.name.trim()
          row.code = payload.code.trim().toUpperCase()
          return { ...row }
        })
      : apiClient.patch<Faculty>(`/faculties/${id}/`, payload).then((r) => r.data),

  remove: (id: number) =>
    useMock()
      ? mockGet(() => {
          removeById(mockFaculties, id)
        })
      : apiClient.delete(`/faculties/${id}/`).then(() => undefined),
}

export const programService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockPrograms, search, ['name', 'code', 'facultyName']))
      : apiClient
          .get<Paginated<EducationalProgram>>('/educational-programs/', { params: { search } })
          .then((r) => r.data),

  create: (payload: EducationalProgramWrite) =>
    useMock()
      ? mockGet(() => {
          const faculty = mockFaculties.find((item) => item.id === payload.facultyId)
          if (!faculty) throw new Error('Faculty not found')
          const row: EducationalProgram = {
            id: nextMockId(),
            facultyId: payload.facultyId,
            facultyName: faculty.name,
            name: payload.name.trim(),
            code: payload.code.trim().toUpperCase(),
          }
          mockPrograms.unshift(row)
          return row
        })
      : apiClient.post<EducationalProgram>('/educational-programs/', payload).then((r) => r.data),

  update: (id: number, payload: EducationalProgramWrite) =>
    useMock()
      ? mockGet(() => {
          const row = mockPrograms.find((item) => item.id === id)
          if (!row) throw new Error('Program not found')
          const faculty = mockFaculties.find((item) => item.id === payload.facultyId)
          if (!faculty) throw new Error('Faculty not found')
          row.facultyId = payload.facultyId
          row.facultyName = faculty.name
          row.name = payload.name.trim()
          row.code = payload.code.trim().toUpperCase()
          return { ...row }
        })
      : apiClient.patch<EducationalProgram>(`/educational-programs/${id}/`, payload).then((r) => r.data),

  remove: (id: number) =>
    useMock()
      ? mockGet(() => {
          removeById(mockPrograms, id)
        })
      : apiClient.delete(`/educational-programs/${id}/`).then(() => undefined),
}

export const curriculumService = {
  list: (search = '', programId?: number) =>
    useMock()
      ? mockGet(() => {
          let rows = mockCurricula
          if (programId) rows = rows.filter((c) => c.programId === programId)
          return pageOf(rows, search, ['name', 'programName'])
        })
      : apiClient
          .get<Paginated<Curriculum>>('/curricula/', {
            params: { search, programId },
          })
          .then((r) => r.data),
}

export const subjectService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockSubjects, search, ['name', 'code']))
      : apiClient.get<Paginated<Subject>>('/subjects/', { params: { search } }).then((r) => r.data),

  create: (payload: SubjectWrite) =>
    useMock()
      ? mockGet(() => {
          const row: Subject = {
            id: nextMockId(),
            name: payload.name.trim(),
            code: payload.code.trim().toUpperCase(),
            creditHours: Number(payload.creditHours),
            description: payload.description?.trim() || '',
          }
          mockSubjects.unshift(row)
          return row
        })
      : apiClient.post<Subject>('/subjects/', payload).then((r) => r.data),

  update: (id: number, payload: SubjectWrite) =>
    useMock()
      ? mockGet(() => {
          const row = mockSubjects.find((item) => item.id === id)
          if (!row) throw new Error('Subject not found')
          row.name = payload.name.trim()
          row.code = payload.code.trim().toUpperCase()
          row.creditHours = Number(payload.creditHours)
          row.description = payload.description?.trim() || ''
          return { ...row }
        })
      : apiClient.patch<Subject>(`/subjects/${id}/`, payload).then((r) => r.data),

  remove: (id: number) =>
    useMock()
      ? mockGet(() => {
          removeById(mockSubjects, id)
        })
      : apiClient.delete(`/subjects/${id}/`).then(() => undefined),
}

export const academicYearService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockAcademicYears, search, ['name']))
      : apiClient.get<Paginated<AcademicYear>>('/academic-years/', { params: { search } }).then((r) => r.data),
}

export const semesterService = {
  list: (search = '', academicYearId?: number) =>
    useMock()
      ? mockGet(() => {
          let rows = mockSemesters
          if (academicYearId) rows = rows.filter((s) => s.academicYearId === academicYearId)
          return pageOf(rows, search, ['academicYearName', 'semesterType'])
        })
      : apiClient
          .get<Paginated<Semester>>('/semesters/', {
            params: { search, academicYearId },
          })
          .then((r) => r.data),
}

export const groupService = {
  list: (search = '') =>
    useMock()
      ? mockGet(() => pageOf(mockGroups, search, ['name', 'programName']))
      : apiClient.get<Paginated<StudentGroup>>('/operations/groups/', { params: { search } }).then((r) => r.data),
}

export const studentService = {
  list: (search = '', unassigned = false) =>
    useMock()
      ? mockGet(() => {
          let rows = mockStudents
          if (unassigned) rows = rows.filter((s) => !s.groupName)
          return pageOf(rows, search, ['fullName', 'email', 'groupName'])
        })
      : apiClient
          .get<Paginated<Student>>('/students/', {
            params: { search, unassigned: unassigned ? 'true' : undefined },
          })
          .then((r) => r.data),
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
      : apiClient
          .get<Paginated<ScheduleRow>>('/operations/schedules/', { params: { search } })
          .then((r) => r.data),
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
