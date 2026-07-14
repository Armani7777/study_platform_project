import type {
  AcademicYear,
  ActivityItem,
  AuthUser,
  Curriculum,
  DashboardStats,
  EducationalProgram,
  Faculty,
  GradeRow,
  ScheduleRow,
  Semester,
  Student,
  StudentGroup,
  Subject,
  Teacher,
  TeachingAssignment,
  University,
} from '@/types'

export const mockUser: AuthUser = {
  id: 1,
  email: 'admin@university.edu',
  fullName: 'Alex Admin',
  role: 'administrator',
  universityId: 1,
  universityName: 'NTU',
  administratorId: 1,
  teacherId: null,
  studentId: null,
}


let mockIdSeq = 1000

export function nextMockId(): number {
  mockIdSeq += 1
  return mockIdSeq
}

export const mockUniversities: University[] = [
  { id: 1, name: 'National Technical University', code: 'NTU', createdAt: '2024-01-10' },
  { id: 2, name: 'City University of Applied Sciences', code: 'CUAS', createdAt: '2024-03-02' },
]

export const mockFaculties: Faculty[] = [
  { id: 1, universityId: 1, universityName: 'NTU', name: 'Computer Science', code: 'CS' },
  { id: 2, universityId: 1, universityName: 'NTU', name: 'Engineering', code: 'ENG' },
  { id: 3, universityId: 2, universityName: 'CUAS', name: 'Business', code: 'BUS' },
]

export const mockPrograms: EducationalProgram[] = [
  { id: 1, facultyId: 1, facultyName: 'Computer Science', name: 'Software Engineering', code: 'SE' },
  { id: 2, facultyId: 1, facultyName: 'Computer Science', name: 'Information Systems', code: 'IS' },
  { id: 3, facultyId: 2, facultyName: 'Engineering', name: 'Mechanical Engineering', code: 'ME' },
]

export const mockCurricula: Curriculum[] = [
  { id: 1, programId: 1, programName: 'Software Engineering', name: '2024', validFrom: '2024-09-01', validTo: null },
  { id: 2, programId: 1, programName: 'Software Engineering', name: '2022', validFrom: '2022-09-01', validTo: '2024-08-31' },
  { id: 3, programId: 2, programName: 'Information Systems', name: '2023', validFrom: '2023-09-01', validTo: null },
]

export const mockSubjects: Subject[] = [
  { id: 1, code: 'DB101', name: 'Database Systems', creditHours: 5 },
  { id: 2, code: 'ALG201', name: 'Algorithms', creditHours: 4 },
  { id: 3, code: 'WEB110', name: 'Web Development', creditHours: 3 },
]

export const mockAcademicYears: AcademicYear[] = [
  { id: 1, universityId: 1, name: '2025-2026', startDate: '2025-09-01', endDate: '2026-06-30' },
  { id: 2, universityId: 1, name: '2024-2025', startDate: '2024-09-01', endDate: '2025-06-30' },
]

export const mockSemesters: Semester[] = [
  {
    id: 1,
    academicYearId: 1,
    academicYearName: '2025-2026',
    semesterType: 'fall',
    startDate: '2025-09-01',
    endDate: '2026-01-15',
    orderNumber: 1,
  },
  {
    id: 2,
    academicYearId: 1,
    academicYearName: '2025-2026',
    semesterType: 'spring',
    startDate: '2026-02-01',
    endDate: '2026-06-30',
    orderNumber: 2,
  },
]

export const mockGroups: StudentGroup[] = [
  {
    id: 1,
    name: 'SE-2201',
    educationalProgramId: 1,
    programName: 'Software Engineering',
    curriculumId: 2,
    curriculumName: '2022',
    admissionYear: 2022,
    studentCount: 2,
  },
  {
    id: 2,
    name: 'SE-2202',
    educationalProgramId: 1,
    programName: 'Software Engineering',
    curriculumId: 2,
    curriculumName: '2022',
    admissionYear: 2022,
    studentCount: 1,
  },
  {
    id: 3,
    name: 'IS-2301',
    educationalProgramId: 2,
    programName: 'Information Systems',
    curriculumId: 3,
    curriculumName: '2023',
    admissionYear: 2023,
    studentCount: 0,
  },
]

export const mockStudents: Student[] = [
  { id: 1, fullName: 'Amina Kassym', email: 'amina@student.edu', groupName: 'SE-2201', status: 'active' },
  { id: 2, fullName: 'Bekzat Nur', email: 'bekzat@student.edu', groupName: 'SE-2201', status: 'active' },
  { id: 3, fullName: 'Dana Omir', email: 'dana@student.edu', groupName: 'SE-2202', status: 'active' },
  { id: 4, fullName: 'Elena Sur', email: 'elena@student.edu', groupName: null, status: 'active' },
]

export const mockTeachers: Teacher[] = [
  { id: 1, fullName: 'John Smith', email: 'john.smith@uni.edu', universityName: 'NTU', status: 'active' },
  { id: 2, fullName: 'Elena Petrova', email: 'elena.p@uni.edu', universityName: 'NTU', status: 'active' },
]

export const mockAssignments: TeachingAssignment[] = [
  {
    id: 1,
    subjectId: 1,
    subjectCode: 'DB101',
    subjectName: 'Database Systems',
    teacherId: 1,
    teacherName: 'John Smith',
    semesterId: 1,
    semesterLabel: '2025-2026 / Fall',
    groupId: 1,
    groupName: 'SE-2201',
    scheduleCount: 1,
  },
  {
    id: 2,
    subjectId: 2,
    subjectCode: 'ALG201',
    subjectName: 'Algorithms',
    teacherId: 2,
    teacherName: 'Elena Petrova',
    semesterId: 1,
    semesterLabel: '2025-2026 / Fall',
    groupId: 1,
    groupName: 'SE-2201',
    scheduleCount: 1,
  },
]

export const mockSchedule: ScheduleRow[] = [
  {
    id: 1,
    assignmentId: 1,
    subjectName: 'Database Systems',
    subjectCode: 'DB101',
    groupName: 'SE-2201',
    teacherName: 'John Smith',
    teacherId: 1,
    groupId: 1,
    semesterId: 1,
    dayOfWeek: 'Monday',
    dayOfWeekNumber: 1,
    startTime: '09:00',
    endTime: '10:30',
    time: '09:00–10:30',
    classroom: 'A-301',
  },
  {
    id: 2,
    assignmentId: 2,
    subjectName: 'Algorithms',
    subjectCode: 'ALG201',
    groupName: 'SE-2201',
    teacherName: 'Elena Petrova',
    teacherId: 2,
    groupId: 1,
    semesterId: 1,
    dayOfWeek: 'Wednesday',
    dayOfWeekNumber: 3,
    startTime: '11:00',
    endTime: '12:30',
    time: '11:00–12:30',
    classroom: 'B-102',
  },
]

export const mockGrades: GradeRow[] = [
  { id: 1, studentName: 'Amina Kassym', subjectName: 'Database Systems', groupName: 'SE-2201', finalScore: 92, letterGrade: 'A' },
  { id: 2, studentName: 'Bekzat Nur', subjectName: 'Database Systems', groupName: 'SE-2201', finalScore: 78, letterGrade: 'B' },
]

export const mockDashboardStats: DashboardStats = {
  students: 1840,
  teachers: 126,
  subjects: 214,
  groups: 68,
  semesters: 2,
}

export const mockActivity: ActivityItem[] = [
  { id: 1, title: 'Teacher assigned', description: 'John Smith → Database Systems · SE-2201', at: '2026-07-13T10:20:00Z' },
  { id: 2, title: 'Student enrolled', description: 'Dana Omir → SE-2202', at: '2026-07-12T16:05:00Z' },
  { id: 3, title: 'Class placed', description: 'Algorithms · Wednesday 11:00 · B-102', at: '2026-07-12T09:40:00Z' },
]

export const DAY_OPTIONS = [
  { value: 1, label: 'Monday' },
  { value: 2, label: 'Tuesday' },
  { value: 3, label: 'Wednesday' },
  { value: 4, label: 'Thursday' },
  { value: 5, label: 'Friday' },
  { value: 6, label: 'Saturday' },
  { value: 7, label: 'Sunday' },
]

export function dayLabel(n: number): string {
  return DAY_OPTIONS.find((d) => d.value === n)?.label ?? String(n)
}
