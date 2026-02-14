"""User repository for data access layer."""

import uuid
from typing import Any

from django.db.models import Q, QuerySet

from apps.users.models.user import User


class UserRepository:
    """Repository for User model data access.

    Encapsulates all database queries for users.
    """

    @staticmethod
    def get_by_id(user_id: uuid.UUID) -> User | None:
        """Get user by ID.

        Args:
            user_id: User UUID

        Returns:
            User instance or None if not found
        """
        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist:
            return None

    @staticmethod
    def get_by_email(email: str) -> User | None:
        """Get user by email.

        Args:
            email: User email address

        Returns:
            User instance or None if not found
        """
        try:
            return User.objects.get(email=email.lower())
        except User.DoesNotExist:
            return None

    @staticmethod
    def get_all(
        *,
        is_active: bool | None = None,
        role: str | None = None,
        search: str | None = None,
    ) -> QuerySet[User]:
        """Get all users with optional filters.

        Args:
            is_active: Filter by active status
            role: Filter by role
            search: Search in email, first_name, last_name

        Returns:
            QuerySet of users
        """
        queryset = User.objects.all()

        if is_active is not None:
            queryset = queryset.filter(is_active=is_active)

        if role:
            queryset = queryset.filter(role=role)

        if search:
            queryset = queryset.filter(
                Q(email__icontains=search)
                | Q(first_name__icontains=search)
                | Q(last_name__icontains=search)
            )

        return queryset

    @staticmethod
    def create(
        *,
        email: str,
        password: str,
        **kwargs: Any,
    ) -> User:
        """Create a new user.

        Args:
            email: User email address
            password: User password
            **kwargs: Additional user fields

        Returns:
            Created user instance
        """
        return User.objects.create_user(
            email=email, password=password, **kwargs
        )

    @staticmethod
    def update(user: User, **kwargs: Any) -> User:
        """Update user fields.

        Args:
            user: User instance to update
            **kwargs: Fields to update

        Returns:
            Updated user instance
        """
        for key, value in kwargs.items():
            setattr(user, key, value)
        user.save()
        return user

    @staticmethod
    def delete(user: User) -> None:
        """Soft delete a user.

        Args:
            user: User instance to delete
        """
        user.delete()

    @staticmethod
    def exists_by_email(email: str) -> bool:
        """Check if user exists by email.

        Args:
            email: Email address to check

        Returns:
            True if user exists
        """
        return User.objects.filter(email=email.lower()).exists()

    @staticmethod
    def count_by_role(role: str) -> int:
        """Count users by role.

        Args:
            role: User role

        Returns:
            Number of users with the role
        """
        return User.objects.filter(role=role, is_active=True).count()
