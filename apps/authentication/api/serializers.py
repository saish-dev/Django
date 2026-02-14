"""Auth API serializers."""

from rest_framework import serializers

from apps.authentication.models.api_key import APIKey


class APIKeySerializer(serializers.ModelSerializer[APIKey]):
    """Serializer for API Key model."""

    class Meta:
        model = APIKey
        fields = [
            "id",
            "name",
            "key",
            "is_active",
            "expires_at",
            "last_used_at",
            "permissions",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "key",
            "last_used_at",
            "created_at",
        ]
        extra_kwargs = {
            "key": {"write_only": False},  # Show key only on creation
        }


class APIKeyCreateSerializer(serializers.Serializer):
    """Serializer for creating API keys."""

    name = serializers.CharField(max_length=255)
    permissions = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        default=list,
    )
    expires_at = serializers.DateTimeField(required=False, allow_null=True)
