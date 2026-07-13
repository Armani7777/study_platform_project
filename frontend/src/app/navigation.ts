export interface NavItem {
  label: string
  to?: string
  icon: string
}

export interface NavSection {
  label: string
  items: NavItem[]
}

export const navigation: NavSection[] = [
  {
    label: 'Overview',
    items: [{ label: 'Dashboard', to: '/dashboard', icon: 'pi pi-home' }],
  },
  {
    label: 'Organization',
    items: [
      { label: 'Universities', to: '/universities', icon: 'pi pi-building' },
      { label: 'Faculties', to: '/faculties', icon: 'pi pi-sitemap' },
      { label: 'Educational Programs', to: '/educational-programs', icon: 'pi pi-book' },
    ],
  },
  {
    label: 'Academic',
    items: [
      { label: 'Curriculum', to: '/curriculum', icon: 'pi pi-list' },
      { label: 'Subjects', to: '/subjects', icon: 'pi pi-bookmark' },
      { label: 'Academic Years', to: '/academic-years', icon: 'pi pi-calendar' },
      { label: 'Semesters', to: '/semesters', icon: 'pi pi-calendar-plus' },
    ],
  },
  {
    label: 'People',
    items: [
      { label: 'Students', to: '/students', icon: 'pi pi-users' },
      { label: 'Teachers', to: '/teachers', icon: 'pi pi-user' },
      { label: 'Groups', to: '/groups', icon: 'pi pi-id-card' },
    ],
  },
  {
    label: 'Education',
    items: [
      { label: 'Schedule', to: '/schedule', icon: 'pi pi-clock' },
      { label: 'Grades', to: '/grades', icon: 'pi pi-chart-bar' },
    ],
  },
  {
    label: 'System',
    items: [{ label: 'Settings', to: '/settings', icon: 'pi pi-cog' }],
  },
]
