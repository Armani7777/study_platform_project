from __future__ import annotations

from django.urls import path

from apps.users.views import LoginView, MeView, TokenRefreshAPIView

urlpatterns = [
    path("auth/login/", LoginView.as_view(), name="auth-login"),
    path("auth/me/", MeView.as_view(), name="auth-me"),
    path("auth/refresh/", TokenRefreshAPIView.as_view(), name="auth-refresh"),
]
