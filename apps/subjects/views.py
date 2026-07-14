from __future__ import annotations

from rest_framework import viewsets

from apps.subjects.models import Subject
from apps.subjects.serializers import SubjectSerializer
from apps.users.permissions import IsAdministratorOrReadOnly
from common.pagination import StandardPagination


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [IsAdministratorOrReadOnly]
    pagination_class = StandardPagination

    def get_queryset(self):
        qs = Subject.objects.all()
        search = self.request.query_params.get("search")
        if search:
            qs = qs.filter(name__icontains=search) | qs.filter(code__icontains=search)
        return qs.distinct()
