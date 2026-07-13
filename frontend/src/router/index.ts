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
        { path: 'dashboard', name: 'dashboard', component: () => import('@/pages/dashboard/DashboardPage.vue') },
        { path: 'universities', name: 'universities', component: () => import('@/pages/organization/UniversitiesPage.vue') },
        { path: 'faculties', name: 'faculties', component: () => import('@/pages/organization/FacultiesPage.vue') },
        { path: 'educational-programs', name: 'educational-programs', component: () => import('@/pages/organization/ProgramsPage.vue') },
        { path: 'curriculum', name: 'curriculum', component: () => import('@/pages/academic/CurriculumPage.vue') },
        { path: 'subjects', name: 'subjects', component: () => import('@/pages/academic/SubjectsPage.vue') },
        { path: 'academic-years', name: 'academic-years', component: () => import('@/pages/academic/AcademicYearsPage.vue') },
        { path: 'semesters', name: 'semesters', component: () => import('@/pages/academic/SemestersPage.vue') },
        { path: 'students', name: 'students', component: () => import('@/pages/people/StudentsPage.vue') },
        { path: 'teachers', name: 'teachers', component: () => import('@/pages/people/TeachersPage.vue') },
        { path: 'groups', name: 'groups', component: () => import('@/pages/people/GroupsPage.vue') },
        { path: 'schedule', name: 'schedule', component: () => import('@/pages/education/SchedulePage.vue') },
        { path: 'grades', name: 'grades', component: () => import('@/pages/education/GradesPage.vue') },
        { path: 'settings', name: 'settings', component: () => import('@/pages/settings/SettingsPage.vue') },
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
  return true
})

export default router
