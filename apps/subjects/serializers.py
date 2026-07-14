from __future__ import annotations

from rest_framework import serializers

from apps.subjects.models import Subject


class SubjectSerializer(serializers.ModelSerializer):
    creditHours = serializers.IntegerField(source="credit_hours")

    class Meta:
        model = Subject
        fields = ("id", "code", "name", "creditHours", "description")
        extra_kwargs = {
            "description": {"required": False, "allow_blank": True},
        }
