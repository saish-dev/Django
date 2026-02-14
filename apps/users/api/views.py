"""User API views."""

import uuid
from typing import Any

from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from apps.users.api.permissions import IsAdminOrSelf
from apps.users.api.serializers import (
    ChangePasswordSerializer,
    UserCreateSerializer,
    UserDetailSerializer,
    UserSerializer,
    UserUpdateSerializer,
)
from apps.users.services.user_service import UserService


class UserViewSet(viewsets.ViewSet):
    """ViewSet for user operations.

    Orchestrates user service calls without business logic.
    """

    def __init__(self, **kwargs: Any) -> None:
        """Initialize viewset."""
        super().__init__(**kwargs)
        self.user_service = UserService()

    def list(self, request: Request) -> Response:
        """List all users.

        Args:
            request: HTTP request

        Returns:
            Response with list of users
        """
        # Get query parameters
        is_active = request.query_params.get("is_active")
        role = request.query_params.get("role")
        search = request.query_params.get("search")

        # Convert is_active to boolean
        is_active_bool = None
        if is_active is not None:
            is_active_bool = is_active.lower() == "true"

        # Get users from service
        users = self.user_service.list_users(
            is_active=is_active_bool,
            role=role,
            search=search,
        )

        # Serialize and return
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

    def retrieve(self, request: Request, pk: str) -> Response:
        """Get user by ID.

        Args:
            request: HTTP request
            pk: User ID

        Returns:
            Response with user details
        """
        user = self.user_service.get_user_by_id(uuid.UUID(pk))
        serializer = UserDetailSerializer(user)
        return Response(serializer.data)

    def create(self, request: Request) -> Response:
        """Create a new user.

        Args:
            request: HTTP request

        Returns:
            Response with created user
        """
        serializer = UserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = self.user_service.create_user(**serializer.validated_data)

        response_serializer = UserDetailSerializer(user)
        return Response(
            response_serializer.data, status=status.HTTP_201_CREATED
        )

    def update(self, request: Request, pk: str) -> Response:
        """Update user.

        Args:
            request: HTTP request
            pk: User ID

        Returns:
            Response with updated user
        """
        serializer = UserUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = self.user_service.update_user(
            uuid.UUID(pk), **serializer.validated_data
        )

        response_serializer = UserDetailSerializer(user)
        return Response(response_serializer.data)

    def destroy(self, request: Request, pk: str) -> Response:
        """Delete user.

        Args:
            request: HTTP request
            pk: User ID

        Returns:
            Response with no content
        """
        self.user_service.delete_user(uuid.UUID(pk))
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=["post"])
    def activate(self, request: Request, pk: str) -> Response:
        """Activate user.

        Args:
            request: HTTP request
            pk: User ID

        Returns:
            Response with updated user
        """
        user = self.user_service.activate_user(uuid.UUID(pk))
        serializer = UserDetailSerializer(user)
        return Response(serializer.data)

    @action(detail=True, methods=["post"])
    def deactivate(self, request: Request, pk: str) -> Response:
        """Deactivate user.

        Args:
            request: HTTP request
            pk: User ID

        Returns:
            Response with updated user
        """
        user = self.user_service.deactivate_user(uuid.UUID(pk))
        serializer = UserDetailSerializer(user)
        return Response(serializer.data)

    @action(detail=True, methods=["post"])
    def change_password(self, request: Request, pk: str) -> Response:
        """Change user password.

        Args:
            request: HTTP request
            pk: User ID

        Returns:
            Response with success message
        """
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        self.user_service.change_password(
            uuid.UUID(pk),
            serializer.validated_data["old_password"],
            serializer.validated_data["new_password"],
        )

        return Response({"message": "Password changed successfully"})

    @action(detail=False, methods=["get"])
    def me(self, request: Request) -> Response:
        """Get current user.

        Args:
            request: HTTP request

        Returns:
            Response with current user details
        """
        serializer = UserDetailSerializer(request.user)
        return Response(serializer.data)
