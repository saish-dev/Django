"""User service for business logic."""

import uuid
from typing import Any

from django.db.models import QuerySet

from apps.users.models.user import User
from apps.users.repositories.user_repository import UserRepository
from shared.exceptions.exceptions import (
    ConflictError,
    NotFoundError,
    ValidationError,
)


class UserService:
    """Service for user business logic.

    Contains all business logic for user operations.
    """

    def __init__(self) -> None:
        """Initialize user service."""
        self.repository = UserRepository()

    def get_user_by_id(self, user_id: uuid.UUID) -> User:
        """Get user by ID.

        Args:
            user_id: User UUID

        Returns:
            User instance

        Raises:
            NotFoundError: If user not found
        """
        user = self.repository.get_by_id(user_id)
        if not user:
            raise NotFoundError(f"User with ID {user_id} not found")
        return user

    def get_user_by_email(self, email: str) -> User:
        """Get user by email.

        Args:
            email: User email address

        Returns:
            User instance

        Raises:
            NotFoundError: If user not found
        """
        user = self.repository.get_by_email(email)
        if not user:
            raise NotFoundError(f"User with email {email} not found")
        return user

    def list_users(
        self,
        *,
        is_active: bool | None = None,
        role: str | None = None,
        search: str | None = None,
    ) -> QuerySet[User]:
        """List users with optional filters.

        Args:
            is_active: Filter by active status
            role: Filter by role
            search: Search query

        Returns:
            QuerySet of users
        """
        return self.repository.get_all(
            is_active=is_active, role=role, search=search
        )

    def create_user(
        self,
        *,
        email: str,
        password: str,
        first_name: str = "",
        last_name: str = "",
        role: str = User.Role.USER,
        **kwargs: Any,
    ) -> User:
        """Create a new user.

        Args:
            email: User email address
            password: User password
            first_name: User first name
            last_name: User last name
            role: User role
            **kwargs: Additional user fields

        Returns:
            Created user instance

        Raises:
            ValidationError: If email is invalid
            ConflictError: If user already exists
        """
        # Validate email
        email = email.lower().strip()
        if not email:
            raise ValidationError("Email is required")

        # Check if user exists
        if self.repository.exists_by_email(email):
            raise ConflictError(f"User with email {email} already exists")

        # Validate password
        if not password or len(password) < 8:
            raise ValidationError("Password must be at least 8 characters")

        # Create user
        user = self.repository.create(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            role=role,
            **kwargs,
        )

        return user

    def update_user(
        self,
        user_id: uuid.UUID,
        **kwargs: Any,
    ) -> User:
        """Update user.

        Args:
            user_id: User UUID
            **kwargs: Fields to update

        Returns:
            Updated user instance

        Raises:
            NotFoundError: If user not found
            ValidationError: If update data is invalid
        """
        user = self.get_user_by_id(user_id)

        # Don't allow email updates through this method
        if "email" in kwargs:
            raise ValidationError("Email cannot be updated")

        # Don't allow password updates through this method
        if "password" in kwargs:
            raise ValidationError(
                "Use change_password method to update password"
            )

        return self.repository.update(user, **kwargs)

    def change_password(
        self,
        user_id: uuid.UUID,
        old_password: str,
        new_password: str,
    ) -> User:
        """Change user password.

        Args:
            user_id: User UUID
            old_password: Current password
            new_password: New password

        Returns:
            Updated user instance

        Raises:
            NotFoundError: If user not found
            ValidationError: If password is invalid
        """
        user = self.get_user_by_id(user_id)

        # Verify old password
        if not user.check_password(old_password):
            raise ValidationError("Invalid current password")

        # Validate new password
        if len(new_password) < 8:
            raise ValidationError("Password must be at least 8 characters")

        # Update password
        user.set_password(new_password)
        user.save()

        return user

    def delete_user(self, user_id: uuid.UUID) -> None:
        """Delete user (soft delete).

        Args:
            user_id: User UUID

        Raises:
            NotFoundError: If user not found
        """
        user = self.get_user_by_id(user_id)
        self.repository.delete(user)

    def activate_user(self, user_id: uuid.UUID) -> User:
        """Activate user.

        Args:
            user_id: User UUID

        Returns:
            Updated user instance

        Raises:
            NotFoundError: If user not found
        """
        user = self.get_user_by_id(user_id)
        return self.repository.update(user, is_active=True)

    def deactivate_user(self, user_id: uuid.UUID) -> User:
        """Deactivate user.

        Args:
            user_id: User UUID

        Returns:
            Updated user instance

        Raises:
            NotFoundError: If user not found
        """
        user = self.get_user_by_id(user_id)
        return self.repository.update(user, is_active=False)

    def verify_email(self, user_id: uuid.UUID) -> User:
        """Verify user email.

        Args:
            user_id: User UUID

        Returns:
            Updated user instance

        Raises:
            NotFoundError: If user not found
        """
        user = self.get_user_by_id(user_id)
        return self.repository.update(user, email_verified=True)
