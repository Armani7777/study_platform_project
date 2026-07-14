from __future__ import annotations

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.universities.models import University
from apps.users.models import Administrator, Student, Teacher, User


class AuthenticationStage1Tests(APITestCase):
    def setUp(self) -> None:
        self.university = University.objects.create(name="National Technical University", code="NTU")

        self.admin = User.objects.create_user(
            username="admin",
            email="admin@university.edu",
            password="admin123",
            first_name="Alex",
            last_name="Admin",
        )
        Administrator.objects.create(user=self.admin, university=self.university)

        self.teacher = User.objects.create_user(
            username="teacher",
            email="john.smith@uni.edu",
            password="teacher123",
            first_name="John",
            last_name="Smith",
        )
        Teacher.objects.create(user=self.teacher, university=self.university)

        self.student = User.objects.create_user(
            username="student",
            email="amina@student.edu",
            password="student123",
            first_name="Amina",
            last_name="Kassym",
        )
        Student.objects.create(user=self.student)

    def test_login_as_administrator(self) -> None:
        response = self.client.post(
            reverse("auth-login"),
            {"email": "admin@university.edu", "password": "admin123"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertEqual(response.data["user"]["role"], "administrator")
        self.assertEqual(response.data["user"]["universityId"], self.university.id)
        self.assertEqual(response.data["user"]["universityName"], "NTU")

    def test_login_as_teacher(self) -> None:
        response = self.client.post(
            reverse("auth-login"),
            {"email": "john.smith@uni.edu", "password": "teacher123"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["user"]["role"], "teacher")
        self.assertEqual(response.data["user"]["teacherId"], self.teacher.teacher_profile.id)

    def test_login_as_student(self) -> None:
        response = self.client.post(
            reverse("auth-login"),
            {"email": "amina@student.edu", "password": "student123"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["user"]["role"], "student")
        self.assertEqual(response.data["user"]["studentId"], self.student.student_profile.id)

    def test_me_requires_token(self) -> None:
        response = self.client.get(reverse("auth-me"))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_me_returns_identity(self) -> None:
        login = self.client.post(
            reverse("auth-login"),
            {"email": "john.smith@uni.edu", "password": "teacher123"},
            format="json",
        )
        token = login.data["access"]
        response = self.client.get(
            reverse("auth-me"),
            HTTP_AUTHORIZATION=f"Bearer {token}",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["role"], "teacher")
        self.assertEqual(response.data["fullName"], "John Smith")

    def test_teacher_cannot_create_group(self) -> None:
        login = self.client.post(
            reverse("auth-login"),
            {"email": "john.smith@uni.edu", "password": "teacher123"},
            format="json",
        )
        token = login.data["access"]
        response = self.client.post(
            reverse("create-group"),
            {},
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {token}",
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_invalid_password(self) -> None:
        response = self.client.post(
            reverse("auth-login"),
            {"email": "admin@university.edu", "password": "wrong"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
