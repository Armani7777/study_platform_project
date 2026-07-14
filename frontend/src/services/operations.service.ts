import type {
  AssignTeacherPayload,
  CreateGroupPayload,
  EnrollmentRecord,
  Paginated,
  PlaceClassPayload,
  RoleDashboard,
  ScheduleConflict,
  ScheduleRow,
  StudentGroup,
  TeachingAssignment,
} from '@/types'
import { apiClient, useMock } from '@/services/http'
import {
  dayLabel,
  mockAssignments,
  mockGroups,
  mockPrograms,
  mockSchedule,
  mockSemesters,
  mockStudents,
  mockSubjects,
  mockTeachers,
  nextMockId,
} from '@/services/mock-data'

function pageOf<T>(items: T[]): Paginated<T> {
  return { count: items.length, results: [...items] }
}

async function mockGet<T>(factory: () => T, ms = 200): Promise<T> {
  await new Promise((r) => setTimeout(r, ms))
  return factory()
}

function parseApiError(error: unknown): Error {
  if (typeof error === 'object' && error !== null && 'response' in error) {
    const response = (error as { response?: { data?: unknown; status?: number } }).response
    const data = response?.data
    if (data && typeof data === 'object') {
      const record = data as Record<string, unknown>
      if (typeof record.detail === 'string' && Array.isArray(record.conflicts)) {
        const err = new Error(record.detail) as Error & { conflicts?: ScheduleConflict[] }
        err.conflicts = record.conflicts as ScheduleConflict[]
        return err
      }
      const messages: string[] = []
      for (const [key, value] of Object.entries(record)) {
        if (key === 'conflicts') continue
        if (Array.isArray(value)) messages.push(`${key}: ${value.join(', ')}`)
        else if (typeof value === 'string') messages.push(value)
      }
      if (messages.length) return new Error(messages.join(' '))
    }
  }
  return error instanceof Error ? error : new Error('Request failed')
}

function timesOverlap(aStart: string, aEnd: string, bStart: string, bEnd: string) {
  return aStart < bEnd && bStart < aEnd
}

function detectMockConflicts(payload: PlaceClassPayload, assignment: TeachingAssignment): ScheduleConflict[] {
  const conflicts: ScheduleConflict[] = []
  for (const slot of mockSchedule) {
    if (slot.dayOfWeekNumber !== payload.dayOfWeek) continue
    if (!timesOverlap(payload.startTime, payload.endTime, slot.startTime, slot.endTime)) continue

    const base = {
      scheduleId: slot.id,
      dayOfWeek: slot.dayOfWeek,
      time: slot.time,
      subjectName: slot.subjectName,
      groupName: slot.groupName,
      teacherName: slot.teacherName,
      classroom: slot.classroom,
    }

    if (slot.classroom.toLowerCase() === payload.classroom.trim().toLowerCase()) {
      conflicts.push({
        ...base,
        type: 'classroom',
        message: `Classroom ${payload.classroom} is already occupied.`,
      })
    }
    if (slot.teacherId === assignment.teacherId) {
      conflicts.push({
        ...base,
        type: 'teacher',
        message: 'Teacher already has a class at this time.',
      })
    }
    if (slot.groupId === assignment.groupId) {
      conflicts.push({
        ...base,
        type: 'group',
        message: 'Group already has a class at this time.',
      })
    }
  }
  return conflicts
}

export const operationsService = {
  createGroup(payload: CreateGroupPayload) {
    if (useMock()) {
      return mockGet(() => {
        const program = mockPrograms.find((p) => p.id === payload.educationalProgramId)
        if (!program) throw new Error('Educational program not found')
        const curriculumName =
          payload.curriculumId === 1 ? '2024' : payload.curriculumId === 2 ? '2022' : '2023'
        const row: StudentGroup = {
          id: nextMockId(),
          name: payload.name.trim(),
          educationalProgramId: payload.educationalProgramId,
          programName: program.name,
          curriculumId: payload.curriculumId,
          curriculumName,
          admissionYear: payload.admissionYear,
          studentCount: 0,
        }
        mockGroups.unshift(row)
        return row
      })
    }
    return apiClient
      .post<StudentGroup>('/operations/create-group/', payload)
      .then((r) => r.data)
      .catch((e) => {
        throw parseApiError(e)
      })
  },

  listGroups(search = '') {
    if (useMock()) {
      return mockGet(() => {
        const q = search.trim().toLowerCase()
        const rows = q
          ? mockGroups.filter(
              (g) =>
                g.name.toLowerCase().includes(q) || g.programName.toLowerCase().includes(q),
            )
          : mockGroups
        return pageOf(rows)
      })
    }
    return apiClient
      .get<Paginated<StudentGroup>>('/operations/groups/', { params: { search } })
      .then((r) => r.data)
  },

  getRoster(groupId: number) {
    if (useMock()) {
      return mockGet(() => {
        const group = mockGroups.find((g) => g.id === groupId)
        if (!group) throw new Error('Group not found')
        const roster: EnrollmentRecord[] = mockStudents
          .filter((s) => s.groupName === group.name)
          .map((s) => ({
            id: s.id,
            studentId: s.id,
            studentName: s.fullName,
            studentEmail: s.email,
            groupId: group.id,
            groupName: group.name,
            status: 'active',
            enrolledAt: new Date().toISOString(),
          }))
        return { group, roster }
      })
    }
    return apiClient
      .get<{ group: StudentGroup; roster: EnrollmentRecord[] }>(
        `/operations/groups/${groupId}/roster/`,
      )
      .then((r) => r.data)
  },

  enrollStudent(payload: { studentId: number; groupId: number }) {
    if (useMock()) {
      return mockGet(() => {
        const student = mockStudents.find((s) => s.id === payload.studentId)
        const group = mockGroups.find((g) => g.id === payload.groupId)
        if (!student || !group) throw new Error('Student or group not found')
        if (student.groupName) {
          throw new Error(
            `Student is already enrolled in ${student.groupName}. Move them between groups instead.`,
          )
        }
        student.groupName = group.name
        group.studentCount += 1
        return {
          id: nextMockId(),
          studentId: student.id,
          studentName: student.fullName,
          studentEmail: student.email,
          groupId: group.id,
          groupName: group.name,
          status: 'active',
          enrolledAt: new Date().toISOString(),
        } satisfies EnrollmentRecord
      })
    }
    return apiClient
      .post<EnrollmentRecord>('/operations/enroll-student/', payload)
      .then((r) => r.data)
      .catch((e) => {
        throw parseApiError(e)
      })
  },

  moveStudent(payload: { studentId: number; targetGroupId: number }) {
    if (useMock()) {
      return mockGet(() => {
        const student = mockStudents.find((s) => s.id === payload.studentId)
        const target = mockGroups.find((g) => g.id === payload.targetGroupId)
        if (!student || !target) throw new Error('Student or group not found')
        if (!student.groupName) throw new Error('Student has no active enrollment to move.')
        const current = mockGroups.find((g) => g.name === student.groupName)
        if (current) current.studentCount = Math.max(0, current.studentCount - 1)
        student.groupName = target.name
        target.studentCount += 1
        return {
          id: nextMockId(),
          studentId: student.id,
          studentName: student.fullName,
          studentEmail: student.email,
          groupId: target.id,
          groupName: target.name,
          status: 'active',
          enrolledAt: new Date().toISOString(),
        } satisfies EnrollmentRecord
      })
    }
    return apiClient
      .post<EnrollmentRecord>('/operations/move-student/', payload)
      .then((r) => r.data)
      .catch((e) => {
        throw parseApiError(e)
      })
  },

  assignTeacher(payload: AssignTeacherPayload) {
    if (useMock()) {
      return mockGet(() => {
        const subject = mockSubjects.find((s) => s.id === payload.subjectId)
        const teacher = mockTeachers.find((t) => t.id === payload.teacherId)
        const semester = mockSemesters.find((s) => s.id === payload.semesterId)
        const group = mockGroups.find((g) => g.id === payload.groupId)
        if (!subject || !teacher || !semester || !group) {
          throw new Error('Missing subject, teacher, semester, or group')
        }
        const existing = mockAssignments.find(
          (a) =>
            a.subjectId === payload.subjectId &&
            a.semesterId === payload.semesterId &&
            a.groupId === payload.groupId,
        )
        if (existing) {
          if (existing.teacherId === payload.teacherId) return { ...existing }
          if (!payload.reassign) {
            throw new Error(
              `${subject.code} is already assigned to ${existing.teacherName} for ${group.name}. Enable reassign to replace.`,
            )
          }
          existing.teacherId = teacher.id
          existing.teacherName = teacher.fullName
          return { ...existing }
        }
        const row: TeachingAssignment = {
          id: nextMockId(),
          subjectId: subject.id,
          subjectCode: subject.code,
          subjectName: subject.name,
          teacherId: teacher.id,
          teacherName: teacher.fullName,
          semesterId: semester.id,
          semesterLabel: `${semester.academicYearName} / ${semester.semesterType === 'fall' ? 'Fall' : 'Spring'}`,
          groupId: group.id,
          groupName: group.name,
          scheduleCount: 0,
        }
        mockAssignments.unshift(row)
        return row
      })
    }
    return apiClient
      .post<TeachingAssignment>('/operations/assign-teacher/', payload)
      .then((r) => r.data)
      .catch((e) => {
        throw parseApiError(e)
      })
  },

  listAssignments(params: { search?: string; semesterId?: number; teacherId?: number } = {}) {
    if (useMock()) {
      return mockGet(() => {
        let rows = [...mockAssignments]
        if (params.semesterId) rows = rows.filter((a) => a.semesterId === params.semesterId)
        if (params.teacherId) rows = rows.filter((a) => a.teacherId === params.teacherId)
        const q = (params.search || '').trim().toLowerCase()
        if (q) {
          rows = rows.filter(
            (a) =>
              a.subjectName.toLowerCase().includes(q) ||
              a.groupName.toLowerCase().includes(q) ||
              a.teacherName.toLowerCase().includes(q),
          )
        }
        return pageOf(rows)
      })
    }
    return apiClient
      .get<Paginated<TeachingAssignment>>('/operations/teaching-assignments/', {
        params: {
          search: params.search,
          semesterId: params.semesterId,
          teacherId: params.teacherId,
        },
      })
      .then((r) => r.data)
  },

  placeClass(payload: PlaceClassPayload) {
    if (useMock()) {
      return mockGet(() => {
        const assignment = mockAssignments.find((a) => a.id === payload.assignmentId)
        if (!assignment) throw new Error('Teaching assignment not found')
        if (payload.endTime <= payload.startTime) {
          throw new Error('End time must be after start time.')
        }
        const conflicts = detectMockConflicts(payload, assignment)
        if (conflicts.length) {
          const err = new Error(
            'Schedule conflicts detected. Resolve them before placing this class.',
          ) as Error & { conflicts?: ScheduleConflict[] }
          err.conflicts = conflicts
          throw err
        }
        const row: ScheduleRow = {
          id: nextMockId(),
          assignmentId: assignment.id,
          subjectName: assignment.subjectName,
          subjectCode: assignment.subjectCode,
          groupName: assignment.groupName,
          teacherName: assignment.teacherName,
          teacherId: assignment.teacherId,
          groupId: assignment.groupId,
          semesterId: assignment.semesterId,
          dayOfWeek: dayLabel(payload.dayOfWeek),
          dayOfWeekNumber: payload.dayOfWeek,
          startTime: payload.startTime,
          endTime: payload.endTime,
          time: `${payload.startTime}–${payload.endTime}`,
          classroom: payload.classroom.trim(),
        }
        mockSchedule.unshift(row)
        assignment.scheduleCount += 1
        return row
      })
    }
    return apiClient
      .post<ScheduleRow>('/operations/place-class/', payload)
      .then((r) => r.data)
      .catch((e) => {
        throw parseApiError(e)
      })
  },

  listSchedules(params: { search?: string; teacherId?: number; groupId?: number } = {}) {
    if (useMock()) {
      return mockGet(() => {
        let rows = [...mockSchedule]
        if (params.teacherId) rows = rows.filter((s) => s.teacherId === params.teacherId)
        if (params.groupId) rows = rows.filter((s) => s.groupId === params.groupId)
        const q = (params.search || '').trim().toLowerCase()
        if (q) {
          rows = rows.filter(
            (s) =>
              s.subjectName.toLowerCase().includes(q) ||
              s.groupName.toLowerCase().includes(q) ||
              s.teacherName.toLowerCase().includes(q) ||
              s.classroom.toLowerCase().includes(q),
          )
        }
        return pageOf(rows)
      })
    }
    return apiClient
      .get<Paginated<ScheduleRow>>('/operations/schedules/', {
        params: {
          search: params.search,
          teacherId: params.teacherId,
          groupId: params.groupId,
        },
      })
      .then((r) => r.data)
  },

  dashboard(_params?: {
    role?: 'administrator' | 'teacher' | 'student'
    teacherId?: number | null
    studentId?: number | null
    email?: string
  }) {
    if (useMock()) {
      const role = _params?.role || 'administrator'
      return mockGet(() => buildMockDashboard(role, _params?.teacherId, _params?.studentId))
    }
    // Role and university come from the JWT — do not spoof via query params.
    return apiClient.get<RoleDashboard>('/operations/dashboard/').then((r) => r.data)
  },
}

function buildMockDashboard(
  role: 'administrator' | 'teacher' | 'student',
  teacherId?: number | null,
  studentId?: number | null,
): RoleDashboard {
  const today = ((new Date().getDay() + 6) % 7) + 1

  if (role === 'teacher') {
    const tid = teacherId || 1
    const courses = mockAssignments.filter((a) => a.teacherId === tid)
    const todayClasses = mockSchedule.filter((s) => s.teacherId === tid && s.dayOfWeekNumber === today)
    const upcoming = mockSchedule.filter((s) => s.teacherId === tid)
    const groups = courses.map((c) => ({
      groupId: c.groupId,
      groupName: c.groupName,
      subjectName: c.subjectName,
      semesterLabel: c.semesterLabel,
    }))
    return {
      role: 'teacher',
      teacherName: mockTeachers.find((t) => t.id === tid)?.fullName || 'Teacher',
      stats: {
        assignedCourses: courses.length,
        assignedGroups: new Set(courses.map((c) => c.groupId)).size,
        weeklyClasses: upcoming.length,
        todayClasses: todayClasses.length,
      },
      todayClasses,
      upcomingSchedule: upcoming,
      assignedGroups: groups,
      courses,
    }
  }

  if (role === 'student') {
    const student = mockStudents.find((s) => s.id === (studentId || 1)) || mockStudents[0]
    const group = mockGroups.find((g) => g.name === student.groupName) || null
    const todayClasses = group
      ? mockSchedule.filter((s) => s.groupId === group.id && s.dayOfWeekNumber === today)
      : []
    const weekly = group ? mockSchedule.filter((s) => s.groupId === group.id) : []
    const subjects = group ? mockAssignments.filter((a) => a.groupId === group.id) : []
    return {
      role: 'student',
      studentName: student.fullName,
      enrollment: group
        ? {
            groupId: group.id,
            groupName: group.name,
            programName: group.programName,
            curriculumName: group.curriculumName,
            admissionYear: group.admissionYear,
            status: 'active',
          }
        : null,
      stats: {
        todayClasses: todayClasses.length,
        currentSubjects: subjects.length,
        weeklyClasses: weekly.length,
      },
      todayClasses,
      weeklySchedule: weekly,
      currentSubjects: subjects,
    }
  }

  return {
    role: 'administrator',
    stats: {
      students: mockStudents.length,
      teachers: mockTeachers.length,
      subjects: mockSubjects.length,
      groups: mockGroups.length,
      semesters: mockSemesters.length,
      teachingAssignments: mockAssignments.length,
      scheduledClasses: mockSchedule.length,
    },
    todayClasses: mockSchedule.filter((s) => s.dayOfWeekNumber === today),
    recentGroups: mockGroups.slice(0, 5),
    recentAssignments: mockAssignments.slice(0, 5),
    recentEnrollments: mockStudents
      .filter((s) => s.groupName)
      .slice(0, 5)
      .map((s) => ({
        id: s.id,
        studentId: s.id,
        studentName: s.fullName,
        studentEmail: s.email,
        groupId: mockGroups.find((g) => g.name === s.groupName)?.id || 0,
        groupName: s.groupName || '',
        status: 'active',
        enrolledAt: new Date().toISOString(),
      })),
    workload: mockTeachers.map((t) => ({
      teacherId: t.id,
      teacherName: t.fullName,
      universityName: t.universityName,
      assignmentCount: mockAssignments.filter((a) => a.teacherId === t.id).length,
      classCount: mockSchedule.filter((s) => s.teacherId === t.id).length,
    })),
  }
}
