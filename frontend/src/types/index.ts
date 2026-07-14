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
  description?: string
}

export interface UniversityWrite {
  name: string
  code: string
}

export interface FacultyWrite {
  universityId: Id
  name: string
  code: string
}

export interface EducationalProgramWrite {
  facultyId: Id
  name: string
  code: string
}

export interface SubjectWrite {
  name: string
  code: string
  creditHours: number
  description?: string
}

export interface AcademicYear {
  id: Id
  universityId: Id
  universityName?: string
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
  orderNumber: number
}

export interface StudentGroup {
  id: Id
  name: string
  educationalProgramId: Id
  programName: string
  curriculumId: Id
  curriculumName: string
  admissionYear: number
  studentCount: number
}

export interface CreateGroupPayload {
  educationalProgramId: Id
  curriculumId: Id
  name: string
  admissionYear: number
}

export interface EnrollmentRecord {
  id: Id
  studentId: Id
  studentName: string
  studentEmail: string
  groupId: Id
  groupName: string
  status: string
  enrolledAt: string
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

export interface TeachingAssignment {
  id: Id
  subjectId: Id
  subjectCode: string
  subjectName: string
  teacherId: Id
  teacherName: string
  semesterId: Id
  semesterLabel: string
  groupId: Id
  groupName: string
  scheduleCount: number
}

export interface AssignTeacherPayload {
  subjectId: Id
  teacherId: Id
  semesterId: Id
  groupId: Id
  reassign?: boolean
}

export interface PlaceClassPayload {
  assignmentId: Id
  dayOfWeek: number
  startTime: string
  endTime: string
  classroom: string
}

export interface ScheduleConflict {
  type: 'classroom' | 'teacher' | 'group'
  message: string
  scheduleId: number
  dayOfWeek: string
  time: string
  subjectName: string
  groupName: string
  teacherName: string
  classroom: string
}

export interface ScheduleRow {
  id: Id
  assignmentId: Id
  subjectName: string
  subjectCode: string
  groupName: string
  teacherName: string
  teacherId: Id
  groupId: Id
  semesterId: Id
  dayOfWeek: string
  dayOfWeekNumber: number
  startTime: string
  endTime: string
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
  teachingAssignments?: number
  scheduledClasses?: number
}

export interface ActivityItem {
  id: Id
  title: string
  description: string
  at: string
}

export type UserRole = 'administrator' | 'teacher' | 'student'

export interface AuthUser {
  id: Id
  email: string
  fullName: string
  role: UserRole
  universityId?: Id | null
  universityName?: string | null
  administratorId?: Id | null
  teacherId?: Id | null
  studentId?: Id | null
}


export interface TeacherWorkloadRow {
  teacherId: Id
  teacherName: string
  universityName: string
  assignmentCount: number
  classCount: number
}

export interface AdministratorDashboard {
  role: 'administrator'
  stats: DashboardStats & {
    teachingAssignments: number
    scheduledClasses: number
  }
  todayClasses: ScheduleRow[]
  recentGroups: StudentGroup[]
  recentAssignments: TeachingAssignment[]
  recentEnrollments: EnrollmentRecord[]
  workload: TeacherWorkloadRow[]
}

export interface TeacherDashboard {
  role: 'teacher'
  teacherName: string
  stats: {
    assignedCourses: number
    assignedGroups: number
    weeklyClasses: number
    todayClasses: number
  }
  todayClasses: ScheduleRow[]
  upcomingSchedule: ScheduleRow[]
  assignedGroups: {
    groupId: Id
    groupName: string
    subjectName: string
    semesterLabel: string
  }[]
  courses: TeachingAssignment[]
}

export interface StudentDashboard {
  role: 'student'
  studentName: string
  enrollment: {
    groupId: Id
    groupName: string
    programName: string
    curriculumName: string
    admissionYear: number
    status: string
  } | null
  stats: {
    todayClasses: number
    currentSubjects: number
    weeklyClasses: number
  }
  todayClasses: ScheduleRow[]
  weeklySchedule: ScheduleRow[]
  currentSubjects: TeachingAssignment[]
}

export type RoleDashboard = AdministratorDashboard | TeacherDashboard | StudentDashboard
