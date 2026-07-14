from __future__ import annotations

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.subjects.views import SubjectViewSet

router = DefaultRouter()
router.register("subjects", SubjectViewSet, basename="subject")

urlpatterns = [
    path("", include(router.urls)),
]
