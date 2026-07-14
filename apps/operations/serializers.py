from __future__ import annotations

from rest_framework import serializers

from apps.academic.models import AcademicYear, Semester
from apps.curriculum.models import Curriculum
from apps.groups.models import StudentGroup
from apps.subjects.models import Subject, SubjectInstance
from apps.universities.models import EducationalProgram
from apps.users.models import Student, Teacher


class CreateAcademicGroupSerializer(serializers.Serializer):
    educationalProgramId = serializers.PrimaryKeyRelatedField(
        source="educational_program",
        queryset=EducationalProgram.objects.all(),
    )
    curriculumId = serializers.PrimaryKeyRelatedField(
        source="curriculum",
        queryset=Curriculum.objects.all(),
    )
    name = serializers.CharField(max_length=50)
    admissionYear = serializers.IntegerField(source="admission_year", min_value=1990, max_value=2100)


class EnrollStudentSerializer(serializers.Serializer):
    studentId = serializers.PrimaryKeyRelatedField(
        source="student",
        queryset=Student.objects.select_related("user").all(),
    )
    groupId = serializers.PrimaryKeyRelatedField(
        source="student_group",
        queryset=StudentGroup.objects.all(),
    )


class MoveStudentSerializer(serializers.Serializer):
    studentId = serializers.PrimaryKeyRelatedField(
        source="student",
        queryset=Student.objects.select_related("user").all(),
    )
    targetGroupId = serializers.PrimaryKeyRelatedField(
        source="target_group",
        queryset=StudentGroup.objects.all(),
    )


class AssignTeacherSerializer(serializers.Serializer):
    subjectId = serializers.PrimaryKeyRelatedField(
        source="subject",
        queryset=Subject.objects.all(),
    )
    teacherId = serializers.PrimaryKeyRelatedField(
        source="teacher",
        queryset=Teacher.objects.select_related("user").all(),
    )
    semesterId = serializers.PrimaryKeyRelatedField(
        source="semester",
        queryset=Semester.objects.select_related("academic_year").all(),
    )
    groupId = serializers.PrimaryKeyRelatedField(
        source="student_group",
        queryset=StudentGroup.objects.all(),
    )
    reassign = serializers.BooleanField(default=False, required=False)


class PlaceClassSerializer(serializers.Serializer):
    assignmentId = serializers.PrimaryKeyRelatedField(
        source="subject_instance",
        queryset=SubjectInstance.objects.select_related(
            "teacher",
            "student_group",
            "subject",
        ).all(),
    )
    dayOfWeek = serializers.IntegerField(source="day_of_week", min_value=1, max_value=7)
    startTime = serializers.TimeField(source="start_time", format="%H:%M", input_formats=["%H:%M", "%H:%M:%S"])
    endTime = serializers.TimeField(source="end_time", format="%H:%M", input_formats=["%H:%M", "%H:%M:%S"])
    classroom = serializers.CharField(max_length=100)


class AcademicYearSerializer(serializers.ModelSerializer):
    universityId = serializers.PrimaryKeyRelatedField(source="university", read_only=True)
    universityName = serializers.CharField(source="university.code", read_only=True)
    startDate = serializers.DateField(source="start_date")
    endDate = serializers.DateField(source="end_date")

    class Meta:
        model = AcademicYear
        fields = ("id", "universityId", "universityName", "name", "startDate", "endDate")


class SemesterSerializer(serializers.ModelSerializer):
    academicYearId = serializers.PrimaryKeyRelatedField(source="academic_year", read_only=True)
    academicYearName = serializers.CharField(source="academic_year.name", read_only=True)
    semesterType = serializers.CharField(source="semester_type")
    startDate = serializers.DateField(source="start_date")
    endDate = serializers.DateField(source="end_date")
    orderNumber = serializers.IntegerField(source="order_number")

    class Meta:
        model = Semester
        fields = (
            "id",
            "academicYearId",
            "academicYearName",
            "semesterType",
            "startDate",
            "endDate",
            "orderNumber",
        )


class CurriculumSerializer(serializers.ModelSerializer):
    programId = serializers.PrimaryKeyRelatedField(source="educational_program", read_only=True)
    programName = serializers.CharField(source="educational_program.name", read_only=True)
    validFrom = serializers.DateField(source="valid_from")
    validTo = serializers.DateField(source="valid_to", allow_null=True)

    class Meta:
        model = Curriculum
        fields = ("id", "programId", "programName", "name", "validFrom", "validTo")


class StudentSerializer(serializers.ModelSerializer):
    fullName = serializers.SerializerMethodField()
    email = serializers.EmailField(source="user.email")
    groupName = serializers.SerializerMethodField()
    status = serializers.CharField(source="user.status")

    class Meta:
        model = Student
        fields = ("id", "fullName", "email", "groupName", "status")

    def get_fullName(self, obj: Student) -> str:
        full = f"{obj.user.first_name} {obj.user.last_name}".strip()
        return full or obj.user.email

    def get_groupName(self, obj: Student) -> str | None:
        active = obj.enrollments.filter(left_at__isnull=True).select_related("student_group").first()
        return active.student_group.name if active else None


class TeacherSerializer(serializers.ModelSerializer):
    fullName = serializers.SerializerMethodField()
    email = serializers.EmailField(source="user.email")
    universityName = serializers.CharField(source="university.code")
    status = serializers.CharField(source="user.status")

    class Meta:
        model = Teacher
        fields = ("id", "fullName", "email", "universityName", "status")

    def get_fullName(self, obj: Teacher) -> str:
        full = f"{obj.user.first_name} {obj.user.last_name}".strip()
        return full or obj.user.email
