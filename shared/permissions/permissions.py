"""Base permission classes."""

from typing import Any

from rest_framework import permissions
from rest_framework.request import Request
from rest_framework.views import APIView


class IsAdminUser(permissions.BasePermission):
    """Permission class for admin users only."""

    def has_permission(self, request: Request, view: APIView) -> bool:
        """Check if user is admin.

        Args:
            request: The request being made
            view: The view being accessed

        Returns:
            True if user is authenticated and is admin
        """
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )


class IsOwnerOrAdmin(permissions.BasePermission):
    """Permission class for object owners or admins."""

    def has_object_permission(
        self, request: Request, view: APIView, obj: Any
    ) -> bool:
        """Check if user is owner or admin.

        Args:
            request: The request being made
            view: The view being accessed
            obj: The object being accessed

        Returns:
            True if user is owner or admin
        """
        if not request.user or not request.user.is_authenticated:
            return False

        # Admin users have full access
        if request.user.is_staff:
            return True

        # Check if user is the owner
        return hasattr(obj, "user") and obj.user == request.user


class ReadOnly(permissions.BasePermission):
    """Permission class for read-only access."""

    def has_permission(self, request: Request, view: APIView) -> bool:
        """Check if request is read-only.

        Args:
            request: The request being made
            view: The view being accessed

        Returns:
            True if request method is safe (GET, HEAD, OPTIONS)
        """
        return request.method in permissions.SAFE_METHODS
