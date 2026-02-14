"""Base model with UUIDv7 primary key and common fields."""

import uuid
from typing import Any

from django.db import models
from django.utils import timezone

from shared.utils.uuidv7 import generate_uuidv7


class BaseModel(models.Model):
    """Abstract base model with UUIDv7 primary key and audit fields.

    All models should inherit from this to ensure consistent
    primary key strategy and audit trail.
    """

    id = models.UUIDField(
        primary_key=True,
        default=generate_uuidv7,
        editable=False,
        help_text="UUIDv7 primary key",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        help_text="Timestamp when the record was created",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Timestamp when the record was last updated",
    )

    class Meta:
        abstract = True
        ordering = ["-created_at"]

    def __str__(self) -> str:
        """Return string representation."""
        return f"{self.__class__.__name__}({self.id})"


class SoftDeleteManager(models.Manager[Any]):
    """Manager that excludes soft-deleted objects by default."""

    def get_queryset(self) -> models.QuerySet[Any]:
        """Return queryset excluding soft-deleted objects."""
        return super().get_queryset().filter(deleted_at__isnull=True)


class SoftDeleteModel(BaseModel):
    """Abstract model with soft delete support.

    Soft delete allows marking records as deleted without
    actually removing them from the database.
    """

    deleted_at = models.DateTimeField(
        null=True,
        blank=True,
        db_index=True,
        help_text="Timestamp when the record was soft-deleted",
    )

    objects = SoftDeleteManager()
    all_objects = models.Manager()

    class Meta:
        abstract = True

    def delete(
        self, using: Any = None, keep_parents: bool = False
    ) -> tuple[int, dict[str, int]]:
        """Soft delete the object by setting deleted_at timestamp."""
        self.deleted_at = timezone.now()
        self.save(update_fields=["deleted_at"])
        return (0, {})

    def hard_delete(self) -> tuple[int, dict[str, int]]:
        """Permanently delete the object from database."""
        return super().delete()

    def restore(self) -> None:
        """Restore a soft-deleted object."""
        self.deleted_at = None
        self.save(update_fields=["deleted_at"])

    @property
    def is_deleted(self) -> bool:
        """Check if the object is soft-deleted."""
        return self.deleted_at is not None
