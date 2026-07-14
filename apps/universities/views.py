from __future__ import annotations

from rest_framework import viewsets

from apps.universities.models import EducationalProgram, Faculty, University
from apps.universities.serializers import (
    EducationalProgramSerializer,
    FacultySerializer,
    UniversitySerializer,
)
from apps.users.permissions import IsAdministratorOrReadOnly, get_identity
from apps.users.identity import university_scope_ids
from common.pagination import StandardPagination


class UniversityViewSet(viewsets.ModelViewSet):
    queryset = University.objects.all()
    serializer_class = UniversitySerializer
    permission_classes = [IsAdministratorOrReadOnly]
    pagination_class = StandardPagination

    def get_queryset(self):
        qs = University.objects.all()
        identity = get_identity(self.request)
        if identity is not None:
            scope = university_scope_ids(identity)
            if scope is not None:
                qs = qs.filter(id__in=scope)
        search = self.request.query_params.get("search")
        if search:
            qs = qs.filter(name__icontains=search) | qs.filter(code__icontains=search)
        return qs.distinct()


class FacultyViewSet(viewsets.ModelViewSet):
    queryset = Faculty.objects.select_related("university").all()
    serializer_class = FacultySerializer
    permission_classes = [IsAdministratorOrReadOnly]
    pagination_class = StandardPagination

    def get_queryset(self):
        qs = Faculty.objects.select_related("university").all()
        identity = get_identity(self.request)
        if identity is not None:
            scope = university_scope_ids(identity)
            if scope is not None:
                qs = qs.filter(university_id__in=scope)
        search = self.request.query_params.get("search")
        if search:
            qs = (
                qs.filter(name__icontains=search)
                | qs.filter(code__icontains=search)
                | qs.filter(university__name__icontains=search)
                | qs.filter(university__code__icontains=search)
            )
        return qs.distinct()


class EducationalProgramViewSet(viewsets.ModelViewSet):
    queryset = EducationalProgram.objects.select_related("faculty").all()
    serializer_class = EducationalProgramSerializer
    permission_classes = [IsAdministratorOrReadOnly]
    pagination_class = StandardPagination

    def get_queryset(self):
        qs = EducationalProgram.objects.select_related("faculty__university").all()
        identity = get_identity(self.request)
        if identity is not None:
            scope = university_scope_ids(identity)
            if scope is not None:
                qs = qs.filter(faculty__university_id__in=scope)
        search = self.request.query_params.get("search")
        if search:
            qs = (
                qs.filter(name__icontains=search)
                | qs.filter(code__icontains=search)
                | qs.filter(faculty__name__icontains=search)
            )
        return qs.distinct()
