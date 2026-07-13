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
  University,
} from '@/types'

export const mockUser: AuthUser = {
  id: 1,
  email: 'admin@university.edu',
  fullName: 'Alex Admin',
  role: 'administrator',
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
  { id: 1, academicYearId: 1, academicYearName: '2025-2026', semesterType: 'fall', startDate: '2025-09-01', endDate: '2026-01-15' },
  { id: 2, academicYearId: 1, academicYearName: '2025-2026', semesterType: 'spring', startDate: '2026-02-01', endDate: '2026-06-30' },
]

export const mockGroups: StudentGroup[] = [
  { id: 1, name: 'SE-2201', programName: 'Software Engineering', admissionYear: 2022, studentCount: 28 },
  { id: 2, name: 'SE-2202', programName: 'Software Engineering', admissionYear: 2022, studentCount: 26 },
  { id: 3, name: 'IS-2301', programName: 'Information Systems', admissionYear: 2023, studentCount: 30 },
]

export const mockStudents: Student[] = [
  { id: 1, fullName: 'Amina Kassym', email: 'amina@student.edu', groupName: 'SE-2201', status: 'active' },
  { id: 2, fullName: 'Bekzat Nur', email: 'bekzat@student.edu', groupName: 'SE-2201', status: 'active' },
  { id: 3, fullName: 'Dana Omir', email: 'dana@student.edu', groupName: 'SE-2202', status: 'active' },
]

export const mockTeachers: Teacher[] = [
  { id: 1, fullName: 'John Smith', email: 'john.smith@uni.edu', universityName: 'NTU', status: 'active' },
  { id: 2, fullName: 'Elena Petrova', email: 'elena.p@uni.edu', universityName: 'NTU', status: 'active' },
]

export const mockSchedule: ScheduleRow[] = [
  { id: 1, subjectName: 'Database Systems', groupName: 'SE-2201', teacherName: 'John Smith', dayOfWeek: 'Monday', time: '09:00–10:30', classroom: 'A-301' },
  { id: 2, subjectName: 'Algorithms', groupName: 'SE-2201', teacherName: 'Elena Petrova', dayOfWeek: 'Wednesday', time: '11:00–12:30', classroom: 'B-102' },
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
  { id: 1, title: 'Grade published', description: 'Database Systems · SE-2201', at: '2026-07-13T10:20:00Z' },
  { id: 2, title: 'New student enrolled', description: 'Dana Omir → SE-2202', at: '2026-07-12T16:05:00Z' },
  { id: 3, title: 'Schedule updated', description: 'Algorithms · Wednesday slot', at: '2026-07-12T09:40:00Z' },
]
