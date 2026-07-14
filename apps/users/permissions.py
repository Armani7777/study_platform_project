from __future__ import annotations

from rest_framework.permissions import BasePermission, SAFE_METHODS

from apps.users.identity import UserIdentity, resolve_identity


def get_identity(request) -> UserIdentity | None:
    if not request.user or not request.user.is_authenticated:
        return None
    cached = getattr(request, "_user_identity", None)
    if cached is not None:
        return cached
    identity = resolve_identity(request.user)
    request._user_identity = identity
    return identity


class IsAuthenticatedWithRole(BasePermission):
    """Requires a valid JWT/session user with an academic role profile."""

    def has_permission(self, request, view) -> bool:
        try:
            return get_identity(request) is not None
        except Exception:
            return False


class HasRole(BasePermission):
    """Base class — set `allowed_roles` on the view or subclass."""

    allowed_roles: tuple[str, ...] = ()

    def has_permission(self, request, view) -> bool:
        roles = getattr(view, "allowed_roles", None) or self.allowed_roles
        if not roles:
            return False
        try:
            identity = get_identity(request)
        except Exception:
            return False
        return identity is not None and identity.role in roles


class IsAdministrator(HasRole):
    allowed_roles = ("administrator",)


class IsTeacher(HasRole):
    allowed_roles = ("teacher",)


class IsStudent(HasRole):
    allowed_roles = ("student",)


class IsAdministratorOrTeacher(HasRole):
    allowed_roles = ("administrator", "teacher")


class IsAdministratorOrReadOnly(BasePermission):
    """Administrators can mutate; any authenticated role can read."""

    def has_permission(self, request, view) -> bool:
        try:
            identity = get_identity(request)
        except Exception:
            return False
        if identity is None:
            return False
        if request.method in SAFE_METHODS:
            return True
        return identity.role == "administrator"
