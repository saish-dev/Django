"""User API permissions."""

from typing import Any

from rest_framework import permissions
from rest_framework.request import Request
from rest_framework.views import APIView


class IsAdminOrSelf(permissions.BasePermission):
    """Permission to only allow admins or the user themselves."""

    def has_object_permission(
        self, request: Request, view: APIView, obj: Any
    ) -> bool:
        """Check if user is admin or accessing their own data.

        Args:
            request: The request being made
            view: The view being accessed
            obj: The object being accessed

        Returns:
            True if user is admin or accessing own data
        """
        if not request.user or not request.user.is_authenticated:
            return False

        # Admin users have full access
        if request.user.is_staff or request.user.is_admin():  # type: ignore[attr-defined]
            return True

        # Users can access their own data
        return obj.id == request.user.id
