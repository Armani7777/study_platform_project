import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth.store'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/login',
      name: 'login',
      component: () => import('@/pages/auth/LoginPage.vue'),
      meta: { guest: true },
    },
    {
      path: '/',
      component: () => import('@/layouts/MainLayout.vue'),
      meta: { requiresAuth: true },
      children: [
        { path: '', redirect: '/dashboard' },
        {
          path: 'dashboard',
          name: 'dashboard',
          component: () => import('@/pages/dashboard/DashboardPage.vue'),
        },
        {
          path: 'universities',
          name: 'universities',
          component: () => import('@/pages/organization/UniversitiesPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'faculties',
          name: 'faculties',
          component: () => import('@/pages/organization/FacultiesPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'educational-programs',
          name: 'educational-programs',
          component: () => import('@/pages/organization/ProgramsPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'curriculum',
          name: 'curriculum',
          component: () => import('@/pages/academic/CurriculumPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'subjects',
          name: 'subjects',
          component: () => import('@/pages/academic/SubjectsPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'academic-years',
          name: 'academic-years',
          component: () => import('@/pages/academic/AcademicYearsPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'semesters',
          name: 'semesters',
          component: () => import('@/pages/academic/SemestersPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'students',
          name: 'students',
          component: () => import('@/pages/people/StudentsPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'teachers',
          name: 'teachers',
          component: () => import('@/pages/people/TeachersPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'groups',
          name: 'groups',
          component: () => import('@/pages/people/GroupsPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'assign-teacher',
          name: 'assign-teacher',
          component: () => import('@/pages/operations/AssignTeacherPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'build-schedule',
          name: 'build-schedule',
          component: () => import('@/pages/operations/BuildSchedulePage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'schedule',
          name: 'schedule',
          component: () => import('@/pages/education/SchedulePage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'grades',
          name: 'grades',
          component: () => import('@/pages/education/GradesPage.vue'),
          meta: { roles: ['administrator'] },
        },
        {
          path: 'my-courses',
          name: 'my-courses',
          component: () => import('@/pages/teacher/MyCoursesPage.vue'),
          meta: { roles: ['teacher'] },
        },
        {
          path: 'my-subjects',
          name: 'my-subjects',
          component: () => import('@/pages/student/MySubjectsPage.vue'),
          meta: { roles: ['student'] },
        },
        {
          path: 'my-schedule',
          name: 'my-schedule',
          component: () => import('@/pages/shared/MySchedulePage.vue'),
          meta: { roles: ['teacher', 'student'] },
        },
        {
          path: 'settings',
          name: 'settings',
          component: () => import('@/pages/settings/SettingsPage.vue'),
        },
      ],
    },
    { path: '/:pathMatch(.*)*', redirect: '/dashboard' },
  ],
})

router.beforeEach((to) => {
  const auth = useAuthStore()
  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    return { name: 'login', query: { redirect: to.fullPath } }
  }
  if (to.meta.guest && auth.isAuthenticated) {
    return { name: 'dashboard' }
  }
  const roles = to.meta.roles as string[] | undefined
  if (roles?.length && auth.user && !roles.includes(auth.user.role)) {
    return { name: 'dashboard' }
  }
  return true
})

export default router
