from __future__ import annotations

from django.urls import path

from apps.operations import views

urlpatterns = [
    # Workflows (intent-named)
    path("operations/create-group/", views.CreateAcademicGroupView.as_view(), name="create-group"),
    path("operations/enroll-student/", views.EnrollStudentView.as_view(), name="enroll-student"),
    path("operations/move-student/", views.MoveStudentView.as_view(), name="move-student"),
    path("operations/assign-teacher/", views.AssignTeacherView.as_view(), name="assign-teacher"),
    path("operations/place-class/", views.PlaceClassView.as_view(), name="place-class"),
    # Operational reads (job-oriented DTOs)
    path("operations/groups/", views.AcademicGroupListView.as_view(), name="operation-groups"),
    path(
        "operations/groups/<int:group_id>/roster/",
        views.GroupRosterView.as_view(),
        name="group-roster",
    ),
    path(
        "operations/teaching-assignments/",
        views.TeachingAssignmentListView.as_view(),
        name="teaching-assignments",
    ),
    path("operations/schedules/", views.ScheduleListView.as_view(), name="operation-schedules"),
    path("operations/dashboard/", views.DashboardView.as_view(), name="operations-dashboard"),
    # Supporting catalogs for workflow forms
    path("academic-years/", views.AcademicYearListView.as_view(), name="academic-years"),
    path("semesters/", views.SemesterListView.as_view(), name="semesters"),
    path("curricula/", views.CurriculumListView.as_view(), name="curricula"),
    path("students/", views.StudentListView.as_view(), name="students"),
    path("teachers/", views.TeacherListView.as_view(), name="teachers"),
]
