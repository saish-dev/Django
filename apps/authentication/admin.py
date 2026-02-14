"""Django admin configuration for auth."""

from django.contrib import admin

from apps.authentication.models.api_key import APIKey


@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):
    """Admin interface for API Key model."""

    list_display = [
        "name",
        "key_preview",
        "is_active",
        "expires_at",
        "last_used_at",
        "created_at",
    ]
    list_filter = ["is_active", "created_at", "expires_at"]
    search_fields = ["name", "key"]
    readonly_fields = ["key", "last_used_at", "created_at", "updated_at"]

    def key_preview(self, obj: APIKey) -> str:
        """Show preview of API key.

        Args:
            obj: API Key instance

        Returns:
            Masked key preview
        """
        return f"{obj.key[:8]}..."

    key_preview.short_description = "Key Preview"  # type: ignore[attr-defined]
