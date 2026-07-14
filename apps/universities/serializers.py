from __future__ import annotations

from rest_framework import serializers

from apps.universities.models import EducationalProgram, Faculty, University


class UniversitySerializer(serializers.ModelSerializer):
    createdAt = serializers.DateTimeField(
        source="created_at",
        read_only=True,
        format="%Y-%m-%d",
    )

    class Meta:
        model = University
        fields = ("id", "name", "code", "createdAt")


class FacultySerializer(serializers.ModelSerializer):
    universityId = serializers.PrimaryKeyRelatedField(
        source="university",
        queryset=University.objects.all(),
    )
    universityName = serializers.CharField(source="university.code", read_only=True)

    class Meta:
        model = Faculty
        fields = ("id", "universityId", "universityName", "name", "code")


class EducationalProgramSerializer(serializers.ModelSerializer):
    facultyId = serializers.PrimaryKeyRelatedField(
        source="faculty",
        queryset=Faculty.objects.all(),
    )
    facultyName = serializers.CharField(source="faculty.name", read_only=True)

    class Meta:
        model = EducationalProgram
        fields = ("id", "facultyId", "facultyName", "name", "code")
