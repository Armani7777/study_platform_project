from __future__ import annotations

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.universities.views import (
    EducationalProgramViewSet,
    FacultyViewSet,
    UniversityViewSet,
)

router = DefaultRouter()
router.register("universities", UniversityViewSet, basename="university")
router.register("faculties", FacultyViewSet, basename="faculty")
router.register(
    "educational-programs",
    EducationalProgramViewSet,
    basename="educational-program",
)

urlpatterns = [
    path("", include(router.urls)),
]
