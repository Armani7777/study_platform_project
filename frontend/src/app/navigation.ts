import type { UserRole } from '@/types'

export interface NavItem {
  /** i18n key under `nav.*` */
  labelKey: string
  to?: string
  icon: string
  roles?: UserRole[]
}

export interface NavSection {
  /** i18n key under `nav.*` */
  labelKey: string
  roles?: UserRole[]
  items: NavItem[]
}

export const navigation: NavSection[] = [
  {
    labelKey: 'nav.overview',
    items: [{ labelKey: 'nav.dashboard', to: '/dashboard', icon: 'pi pi-home' }],
  },
  {
    labelKey: 'nav.academicOperations',
    roles: ['administrator'],
    items: [
      { labelKey: 'nav.studentGroups', to: '/groups', icon: 'pi pi-id-card', roles: ['administrator'] },
      {
        labelKey: 'nav.assignTeacher',
        to: '/assign-teacher',
        icon: 'pi pi-user-plus',
        roles: ['administrator'],
      },
      {
        labelKey: 'nav.buildSchedule',
        to: '/build-schedule',
        icon: 'pi pi-calendar-plus',
        roles: ['administrator'],
      },
    ],
  },
  {
    labelKey: 'nav.myTeaching',
    roles: ['teacher'],
    items: [
      { labelKey: 'nav.myCourses', to: '/my-courses', icon: 'pi pi-bookmark', roles: ['teacher'] },
      { labelKey: 'nav.mySchedule', to: '/my-schedule', icon: 'pi pi-clock', roles: ['teacher'] },
    ],
  },
  {
    labelKey: 'nav.myStudies',
    roles: ['student'],
    items: [
      { labelKey: 'nav.mySubjects', to: '/my-subjects', icon: 'pi pi-book', roles: ['student'] },
      { labelKey: 'nav.mySchedule', to: '/my-schedule', icon: 'pi pi-clock', roles: ['student'] },
    ],
  },
  {
    labelKey: 'nav.organization',
    roles: ['administrator'],
    items: [
      { labelKey: 'nav.universities', to: '/universities', icon: 'pi pi-building' },
      { labelKey: 'nav.faculties', to: '/faculties', icon: 'pi pi-sitemap' },
      { labelKey: 'nav.educationalPrograms', to: '/educational-programs', icon: 'pi pi-book' },
    ],
  },
  {
    labelKey: 'nav.academicCatalog',
    roles: ['administrator'],
    items: [
      { labelKey: 'nav.curriculum', to: '/curriculum', icon: 'pi pi-list' },
      { labelKey: 'nav.subjects', to: '/subjects', icon: 'pi pi-bookmark' },
      { labelKey: 'nav.academicYears', to: '/academic-years', icon: 'pi pi-calendar' },
      { labelKey: 'nav.semesters', to: '/semesters', icon: 'pi pi-calendar-plus' },
    ],
  },
  {
    labelKey: 'nav.people',
    roles: ['administrator'],
    items: [
      { labelKey: 'nav.students', to: '/students', icon: 'pi pi-users' },
      { labelKey: 'nav.teachers', to: '/teachers', icon: 'pi pi-user' },
    ],
  },
  {
    labelKey: 'nav.education',
    roles: ['administrator'],
    items: [
      { labelKey: 'nav.scheduleOverview', to: '/schedule', icon: 'pi pi-clock' },
      { labelKey: 'nav.grades', to: '/grades', icon: 'pi pi-chart-bar' },
    ],
  },
  {
    labelKey: 'nav.system',
    items: [{ labelKey: 'nav.settings', to: '/settings', icon: 'pi pi-cog' }],
  },
]

export function navigationForRole(role: UserRole): NavSection[] {
  return navigation
    .filter((section) => !section.roles || section.roles.includes(role))
    .map((section) => ({
      ...section,
      items: section.items.filter((item) => !item.roles || item.roles.includes(role)),
    }))
    .filter((section) => section.items.length > 0)
}
