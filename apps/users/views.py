from __future__ import annotations

from rest_framework import status
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenRefreshView

from apps.users.identity import resolve_identity
from apps.users.permissions import get_identity
from apps.users.serializers import LoginSerializer


class LoginView(APIView):
    """Sign in with email and password; receive JWT + role identity."""

    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except AuthenticationFailed as exc:
            return Response({"detail": exc.detail}, status=status.HTTP_401_UNAUTHORIZED)
        data = serializer.validated_data
        return Response(
            {
                "token": data["access"],
                "access": data["access"],
                "refresh": data["refresh"],
                "user": data["user"],
            },
            status=status.HTTP_200_OK,
        )


class MeView(APIView):
    """Return the authenticated user's academic identity."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        identity = get_identity(request)
        if identity is None:
            identity = resolve_identity(request.user)
        return Response(identity.to_dict())


class TokenRefreshAPIView(TokenRefreshView):
    permission_classes = [AllowAny]
