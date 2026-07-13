export type Id = number

export interface Paginated<T> {
  count: number
  results: T[]
}

export interface ListParams {
  page?: number
  pageSize?: number
  search?: string
  ordering?: string
}

export interface University {
  id: Id
  name: string
  code: string
  createdAt: string
}

export interface Faculty {
  id: Id
  universityId: Id
  universityName: string
  name: string
  code: string
}

export interface EducationalProgram {
  id: Id
  facultyId: Id
  facultyName: string
  name: string
  code: string
}

export interface Curriculum {
  id: Id
  programId: Id
  programName: string
  name: string
  validFrom: string
  validTo: string | null
}

export interface Subject {
  id: Id
  code: string
  name: string
  creditHours: number
}

export interface AcademicYear {
  id: Id
  universityId: Id
  name: string
  startDate: string
  endDate: string
}

export interface Semester {
  id: Id
  academicYearId: Id
  academicYearName: string
  semesterType: 'fall' | 'spring'
  startDate: string
  endDate: string
}

export interface StudentGroup {
  id: Id
  name: string
  programName: string
  admissionYear: number
  studentCount: number
}

export interface Student {
  id: Id
  fullName: string
  email: string
  groupName: string | null
  status: string
}

export interface Teacher {
  id: Id
  fullName: string
  email: string
  universityName: string
  status: string
}

export interface ScheduleRow {
  id: Id
  subjectName: string
  groupName: string
  teacherName: string
  dayOfWeek: string
  time: string
  classroom: string
}

export interface GradeRow {
  id: Id
  studentName: string
  subjectName: string
  groupName: string
  finalScore: number
  letterGrade: string
}

export interface DashboardStats {
  students: number
  teachers: number
  subjects: number
  groups: number
  semesters: number
}

export interface ActivityItem {
  id: Id
  title: string
  description: string
  at: string
}

export interface AuthUser {
  id: Id
  email: string
  fullName: string
  role: 'administrator' | 'teacher' | 'student'
}
