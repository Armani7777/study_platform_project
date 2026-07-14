from __future__ import annotations

from rest_framework import serializers
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.tokens import RefreshToken

from apps.users.identity import authenticate_with_email, resolve_identity


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate(self, attrs):
        try:
            user = authenticate_with_email(attrs["email"], attrs["password"])
        except AuthenticationFailed as exc:
            # Re-raise so LoginView can return HTTP 401.
            raise AuthenticationFailed(detail=exc.detail) from exc
        identity = resolve_identity(user)
        refresh = RefreshToken.for_user(user)
        return {
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": identity.to_dict(),
        }
