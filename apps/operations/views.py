from __future__ import annotations

from django.core.exceptions import ValidationError as DjangoValidationError
from django.db.models import Count, Prefetch
from rest_framework import status
from apps.users.permissions import IsAdministrator, IsAuthenticatedWithRole, get_identity
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.academic.models import AcademicYear, Semester
from apps.curriculum.models import Curriculum
from apps.groups.models import Enrollment, StudentGroup
from apps.operations import services
from apps.operations.exceptions import WorkflowConflict
from apps.operations.serializers import (
    AcademicYearSerializer,
    AssignTeacherSerializer,
    CreateAcademicGroupSerializer,
    CurriculumSerializer,
    EnrollStudentSerializer,
    MoveStudentSerializer,
    PlaceClassSerializer,
    SemesterSerializer,
    StudentSerializer,
    TeacherSerializer,
)
from apps.schedule.models import Schedule
from apps.subjects.models import SubjectInstance
from apps.users.models import Student, Teacher
from common.pagination import StandardPagination


def _validation_error_response(exc: DjangoValidationError) -> Response:
    if hasattr(exc, "message_dict"):
        detail = exc.message_dict
    elif hasattr(exc, "messages"):
        detail = {"detail": list(exc.messages)}
    else:
        detail = {"detail": str(exc)}
    return Response(detail, status=status.HTTP_400_BAD_REQUEST)


class CreateAcademicGroupView(APIView):
    """Create a student cohort for a program and curriculum version."""

    permission_classes = [IsAdministrator]

    def post(self, request):
        serializer = CreateAcademicGroupSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            group = services.create_academic_group(**serializer.validated_data)
        except DjangoValidationError as exc:
            return _validation_error_response(exc)
        return Response(services.serialize_group(group), status=status.HTTP_201_CREATED)


class EnrollStudentView(APIView):
    """Place a student into a group for the academic year."""

    permission_classes = [IsAdministrator]

    def post(self, request):
        serializer = EnrollStudentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            enrollment = services.enroll_student_into_group(**serializer.validated_data)
        except DjangoValidationError as exc:
            return _validation_error_response(exc)
        return Response(services.serialize_enrollment(enrollment), status=status.HTTP_201_CREATED)


class MoveStudentView(APIView):
    """Transfer a student from their current group to another."""

    permission_classes = [IsAdministrator]

    def post(self, request):
        serializer = MoveStudentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            enrollment = services.move_student_between_groups(**serializer.validated_data)
        except DjangoValidationError as exc:
            return _validation_error_response(exc)
        return Response(services.serialize_enrollment(enrollment), status=status.HTTP_200_OK)


class AssignTeacherView(APIView):
    """Assign a teacher to teach a subject to a group in a semester."""

    permission_classes = [IsAdministrator]

    def post(self, request):
        serializer = AssignTeacherSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        reassign = data.pop("reassign", False)
        try:
            instance = services.assign_teacher_to_group(**data, reassign=reassign)
        except DjangoValidationError as exc:
            return _validation_error_response(exc)
        instance = (
            SubjectInstance.objects.select_related(
                "subject",
                "teacher__user",
                "semester__academic_year",
                "student_group",
            )
            .annotate(schedule_count=Count("schedules"))
            .get(pk=instance.pk)
        )
        return Response(services.serialize_assignment(instance), status=status.HTTP_201_CREATED)


class PlaceClassView(APIView):
    """Add a weekly class slot for a teaching assignment, with conflict checks."""

    permission_classes = [IsAdministrator]

    def post(self, request):
        serializer = PlaceClassSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            slot = services.place_class_in_schedule(**serializer.validated_data)
        except DjangoValidationError as exc:
            return _validation_error_response(exc)
        except WorkflowConflict as exc:
            return Response(exc.detail, status=status.HTTP_409_CONFLICT)

        slot = Schedule.objects.select_related(
            "subject_instance__subject",
            "subject_instance__teacher__user",
            "subject_instance__student_group",
        ).get(pk=slot.pk)
        return Response(services.serialize_schedule(slot), status=status.HTTP_201_CREATED)


class AcademicGroupListView(APIView):
    permission_classes = [IsAdministrator]
    pagination_class = StandardPagination

    def get(self, request):
        qs = StudentGroup.objects.select_related(
            "educational_program",
            "curriculum",
        ).order_by("educational_program__code", "name")
        search = request.query_params.get("search")
        if search:
            qs = (
                qs.filter(name__icontains=search)
                | qs.filter(educational_program__name__icontains=search)
                | qs.filter(educational_program__code__icontains=search)
            ).distinct()

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response(
            [services.serialize_group(g) for g in page],
        )


class GroupRosterView(APIView):
    permission_classes = [IsAdministrator]

    def get(self, request, group_id: int):
        try:
            group = StudentGroup.objects.select_related(
                "educational_program",
                "curriculum",
            ).get(pk=group_id)
        except StudentGroup.DoesNotExist:
            return Response({"detail": "Group not found."}, status=status.HTTP_404_NOT_FOUND)

        enrollments = (
            Enrollment.objects.select_related("student__user", "student_group")
            .filter(student_group=group, left_at__isnull=True)
            .order_by("student__user__last_name", "student__user__first_name")
        )
        return Response(
            {
                "group": services.serialize_group(group),
                "roster": [services.serialize_enrollment(e) for e in enrollments],
            },
        )


class TeachingAssignmentListView(APIView):
    permission_classes = [IsAuthenticatedWithRole]
    pagination_class = StandardPagination

    def get(self, request):
        identity = get_identity(request)
        qs = (
            SubjectInstance.objects.select_related(
                "subject",
                "teacher__user",
                "semester__academic_year",
                "student_group",
            )
            .annotate(schedule_count=Count("schedules"))
            .order_by("-created_at")
        )
        semester_id = request.query_params.get("semesterId")
        teacher_id = request.query_params.get("teacherId")
        group_id = request.query_params.get("groupId")
        search = request.query_params.get("search")

        if identity and identity.role == "teacher":
            qs = qs.filter(teacher_id=identity.teacher_id)
        elif identity and identity.role == "student":
            active = (
                Enrollment.objects.filter(student_id=identity.student_id, left_at__isnull=True)
                .values_list("student_group_id", flat=True)
                .first()
            )
            qs = qs.filter(student_group_id=active) if active else qs.none()
        else:
            if teacher_id:
                qs = qs.filter(teacher_id=teacher_id)
            if group_id:
                qs = qs.filter(student_group_id=group_id)

        if semester_id:
            qs = qs.filter(semester_id=semester_id)
        if search:
            qs = (
                qs.filter(subject__name__icontains=search)
                | qs.filter(subject__code__icontains=search)
                | qs.filter(student_group__name__icontains=search)
                | qs.filter(teacher__user__last_name__icontains=search)
            ).distinct()

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response(
            [services.serialize_assignment(i) for i in page],
        )


class ScheduleListView(APIView):
    permission_classes = [IsAuthenticatedWithRole]
    pagination_class = StandardPagination

    def get(self, request):
        identity = get_identity(request)
        qs = Schedule.objects.select_related(
            "subject_instance__subject",
            "subject_instance__teacher__user",
            "subject_instance__student_group",
        ).order_by("day_of_week", "start_time")

        teacher_id = request.query_params.get("teacherId")
        group_id = request.query_params.get("groupId")
        semester_id = request.query_params.get("semesterId")
        search = request.query_params.get("search")

        if identity and identity.role == "teacher":
            qs = qs.filter(subject_instance__teacher_id=identity.teacher_id)
        elif identity and identity.role == "student":
            active = (
                Enrollment.objects.filter(student_id=identity.student_id, left_at__isnull=True)
                .values_list("student_group_id", flat=True)
                .first()
            )
            qs = qs.filter(subject_instance__student_group_id=active) if active else qs.none()
        else:
            if teacher_id:
                qs = qs.filter(subject_instance__teacher_id=teacher_id)
            if group_id:
                qs = qs.filter(subject_instance__student_group_id=group_id)

        if semester_id:
            qs = qs.filter(subject_instance__semester_id=semester_id)
        if search:
            qs = (
                qs.filter(subject_instance__subject__name__icontains=search)
                | qs.filter(subject_instance__student_group__name__icontains=search)
                | qs.filter(classroom__icontains=search)
                | qs.filter(subject_instance__teacher__user__last_name__icontains=search)
            ).distinct()

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response(
            [services.serialize_schedule(s) for s in page],
        )


class DashboardView(APIView):
    """Role-aware operational dashboard based on the authenticated identity."""

    permission_classes = [IsAuthenticatedWithRole]

    def get(self, request):
        identity = get_identity(request)
        if identity is None:
            return Response({"detail": "Authentication required."}, status=status.HTTP_401_UNAUTHORIZED)

        if identity.role == "teacher":
            teacher = Teacher.objects.select_related("user", "university").filter(pk=identity.teacher_id).first()
            if teacher is None:
                return Response({"detail": "Teacher profile not found."}, status=status.HTTP_404_NOT_FOUND)
            return Response(services.build_teacher_dashboard(teacher=teacher))

        if identity.role == "student":
            student = Student.objects.select_related("user").filter(pk=identity.student_id).first()
            if student is None:
                return Response({"detail": "Student profile not found."}, status=status.HTTP_404_NOT_FOUND)
            return Response(services.build_student_dashboard(student=student))

        return Response(services.build_administrator_dashboard())


class AcademicYearListView(APIView):
    permission_classes = [IsAdministrator]
    pagination_class = StandardPagination

    def get(self, request):
        qs = AcademicYear.objects.select_related("university").all()
        search = request.query_params.get("search")
        if search:
            qs = (qs.filter(name__icontains=search) | qs.filter(university__code__icontains=search)).distinct()
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response(AcademicYearSerializer(page, many=True).data)


class SemesterListView(APIView):
    permission_classes = [IsAdministrator]
    pagination_class = StandardPagination

    def get(self, request):
        qs = Semester.objects.select_related("academic_year").all()
        year_id = request.query_params.get("academicYearId")
        search = request.query_params.get("search")
        if year_id:
            qs = qs.filter(academic_year_id=year_id)
        if search:
            qs = (
                qs.filter(academic_year__name__icontains=search)
                | qs.filter(semester_type__icontains=search)
            ).distinct()
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response(SemesterSerializer(page, many=True).data)


class CurriculumListView(APIView):
    permission_classes = [IsAdministrator]
    pagination_class = StandardPagination

    def get(self, request):
        qs = Curriculum.objects.select_related("educational_program").all()
        program_id = request.query_params.get("programId")
        search = request.query_params.get("search")
        if program_id:
            qs = qs.filter(educational_program_id=program_id)
        if search:
            qs = (
                qs.filter(name__icontains=search)
                | qs.filter(educational_program__name__icontains=search)
            ).distinct()
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response(CurriculumSerializer(page, many=True).data)


class StudentListView(APIView):
    permission_classes = [IsAdministrator]
    pagination_class = StandardPagination

    def get(self, request):
        qs = Student.objects.select_related("user").prefetch_related(
            Prefetch(
                "enrollments",
                queryset=Enrollment.objects.filter(left_at__isnull=True).select_related("student_group"),
            ),
        )
        search = request.query_params.get("search")
        unassigned = request.query_params.get("unassigned")
        if search:
            qs = (
                qs.filter(user__email__icontains=search)
                | qs.filter(user__first_name__icontains=search)
                | qs.filter(user__last_name__icontains=search)
            ).distinct()
        if unassigned in {"1", "true", "True"}:
            qs = qs.exclude(enrollments__left_at__isnull=True).distinct()
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response(StudentSerializer(page, many=True).data)


class TeacherListView(APIView):
    permission_classes = [IsAdministrator]
    pagination_class = StandardPagination

    def get(self, request):
        qs = Teacher.objects.select_related("user", "university").all()
        search = request.query_params.get("search")
        if search:
            qs = (
                qs.filter(user__email__icontains=search)
                | qs.filter(user__first_name__icontains=search)
                | qs.filter(user__last_name__icontains=search)
                | qs.filter(university__code__icontains=search)
            ).distinct()
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response(TeacherSerializer(page, many=True).data)
