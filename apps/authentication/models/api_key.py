"""API Key model for service-to-service authentication."""

import secrets
from typing import Any

from django.db import models

from shared.models.base_model import BaseModel


class APIKey(BaseModel):
    """API Key model for service authentication.

    Allows services to authenticate without user credentials.
    """

    name = models.CharField(
        max_length=255,
        help_text="Descriptive name for this API key",
    )
    key = models.CharField(
        max_length=64,
        unique=True,
        db_index=True,
        help_text="The API key value",
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Whether this API key is active",
    )
    expires_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Expiration date for this API key",
    )
    last_used_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Last time this API key was used",
    )
    permissions = models.JSONField(
        default=list,
        help_text="List of permissions for this API key",
    )

    class Meta:
        db_table = "api_keys"
        verbose_name = "API Key"
        verbose_name_plural = "API Keys"
        indexes = [
            models.Index(fields=["key", "is_active"]),
        ]

    def __str__(self) -> str:
        """Return string representation."""
        return f"{self.name} ({self.key[:8]}...)"

    @classmethod
    def generate_key(cls) -> str:
        """Generate a secure random API key.

        Returns:
            Random API key string
        """
        return secrets.token_urlsafe(48)

    def is_valid(self) -> bool:
        """Check if API key is valid.

        Returns:
            True if key is active and not expired
        """
        if not self.is_active:
            return False

        if self.expires_at and self.expires_at < models.functions.Now():
            return False

        return True

    def has_permission(self, permission: str) -> bool:
        """Check if API key has a specific permission.

        Args:
            permission: Permission to check

        Returns:
            True if key has the permission
        """
        return permission in self.permissions
