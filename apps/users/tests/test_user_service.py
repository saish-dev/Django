"""Unit tests for user service."""

import uuid

import pytest

from apps.users.models.user import User
from apps.users.services.user_service import UserService
from shared.exceptions.exceptions import (
    ConflictError,
    NotFoundError,
    ValidationError,
)


@pytest.mark.unit
class TestUserService:
    """Test cases for UserService."""

    def test_create_user_success(self, db: None) -> None:
        """Test successful user creation.

        Args:
            db: Database fixture
        """
        service = UserService()
        user = service.create_user(
            email="newuser@example.com",
            password="securepass123",
            first_name="New",
            last_name="User",
        )

        assert user.email == "newuser@example.com"
        assert user.first_name == "New"
        assert user.last_name == "User"
        assert user.role == User.Role.USER
        assert user.check_password("securepass123")

    def test_create_user_duplicate_email(self, db: None, user: User) -> None:
        """Test creating user with duplicate email fails.

        Args:
            db: Database fixture
            user: Existing user fixture
        """
        service = UserService()

        with pytest.raises(ConflictError) as exc_info:
            service.create_user(
                email=user.email,
                password="password123",
            )

        assert "already exists" in str(exc_info.value)

    def test_create_user_invalid_password(self, db: None) -> None:
        """Test creating user with short password fails.

        Args:
            db: Database fixture
        """
        service = UserService()

        with pytest.raises(ValidationError) as exc_info:
            service.create_user(
                email="test@example.com",
                password="short",
            )

        assert "at least 8 characters" in str(exc_info.value)

    def test_get_user_by_id(self, db: None, user: User) -> None:
        """Test getting user by ID.

        Args:
            db: Database fixture
            user: User fixture
        """
        service = UserService()
        retrieved_user = service.get_user_by_id(user.id)

        assert retrieved_user.id == user.id
        assert retrieved_user.email == user.email

    def test_get_user_by_id_not_found(self, db: None) -> None:
        """Test getting non-existent user raises NotFoundError.

        Args:
            db: Database fixture
        """
        service = UserService()

        with pytest.raises(NotFoundError):
            service.get_user_by_id(uuid.uuid4())

    def test_update_user(self, db: None, user: User) -> None:
        """Test updating user.

        Args:
            db: Database fixture
            user: User fixture
        """
        service = UserService()
        updated_user = service.update_user(
            user.id,
            first_name="Updated",
            last_name="Name",
        )

        assert updated_user.first_name == "Updated"
        assert updated_user.last_name == "Name"

    def test_change_password(self, db: None, user: User) -> None:
        """Test changing user password.

        Args:
            db: Database fixture
            user: User fixture
        """
        service = UserService()
        updated_user = service.change_password(
            user.id,
            old_password="testpass123",
            new_password="newpass123",
        )

        assert updated_user.check_password("newpass123")

    def test_change_password_invalid_old(self, db: None, user: User) -> None:
        """Test changing password with invalid old password fails.

        Args:
            db: Database fixture
            user: User fixture
        """
        service = UserService()

        with pytest.raises(ValidationError) as exc_info:
            service.change_password(
                user.id,
                old_password="wrongpass",
                new_password="newpass123",
            )

        assert "Invalid current password" in str(exc_info.value)

    def test_activate_deactivate_user(self, db: None, user: User) -> None:
        """Test activating and deactivating user.

        Args:
            db: Database fixture
            user: User fixture
        """
        service = UserService()

        # Deactivate
        deactivated = service.deactivate_user(user.id)
        assert not deactivated.is_active

        # Activate
        activated = service.activate_user(user.id)
        assert activated.is_active
