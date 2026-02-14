"""User model with UUIDv7 primary key."""

from typing import Any

from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models

from shared.models.base_model import SoftDeleteModel


class UserManager(BaseUserManager["User"]):
    """Custom user manager."""

    def create_user(
        self,
        email: str,
        password: str | None = None,
        **extra_fields: Any,
    ) -> "User":
        """Create and save a regular user.

        Args:
            email: User email address
            password: User password
            **extra_fields: Additional user fields

        Returns:
            Created user instance

        Raises:
            ValueError: If email is not provided
        """
        if not email:
            raise ValueError("Email address is required")

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(
        self,
        email: str,
        password: str | None = None,
        **extra_fields: Any,
    ) -> "User":
        """Create and save a superuser.

        Args:
            email: User email address
            password: User password
            **extra_fields: Additional user fields

        Returns:
            Created superuser instance
        """
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True")

        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin, SoftDeleteModel):
    """Custom user model with email authentication.

    Uses UUIDv7 as primary key and email for authentication.
    """

    class Role(models.TextChoices):
        """User role choices."""

        ADMIN = "ADMIN", "Admin"
        MANAGER = "MANAGER", "Manager"
        USER = "USER", "User"

    email = models.EmailField(
        unique=True,
        db_index=True,
        help_text="User email address (used for authentication)",
    )
    first_name = models.CharField(
        max_length=150,
        blank=True,
        help_text="User first name",
    )
    last_name = models.CharField(
        max_length=150,
        blank=True,
        help_text="User last name",
    )
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.USER,
        db_index=True,
        help_text="User role",
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Designates whether this user should be treated as active",
    )
    is_staff = models.BooleanField(
        default=False,
        help_text="Designates whether the user can log into the admin site",
    )
    email_verified = models.BooleanField(
        default=False,
        help_text="Designates whether the user has verified their email",
    )
    last_login_ip = models.GenericIPAddressField(
        null=True,
        blank=True,
        help_text="IP address of last login",
    )

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS: list[str] = []

    class Meta:
        db_table = "users"
        verbose_name = "user"
        verbose_name_plural = "users"
        indexes = [
            models.Index(fields=["email", "is_active"]),
            models.Index(fields=["role", "is_active"]),
        ]

    def __str__(self) -> str:
        """Return string representation."""
        return self.email

    @property
    def full_name(self) -> str:
        """Get user's full name."""
        return f"{self.first_name} {self.last_name}".strip() or self.email

    def is_admin(self) -> bool:
        """Check if user is admin."""
        return self.role == self.Role.ADMIN or self.is_superuser

    def is_manager(self) -> bool:
        """Check if user is manager or admin."""
        return (
            self.role in [self.Role.ADMIN, self.Role.MANAGER]
            or self.is_superuser
        )
