"""User API serializers."""

import uuid

from rest_framework import serializers

from apps.users.models.user import User


class UserSerializer(serializers.ModelSerializer[User]):
    """Serializer for User model."""

    full_name = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "full_name",
            "role",
            "is_active",
            "email_verified",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "email_verified",
            "created_at",
            "updated_at",
        ]


class UserCreateSerializer(serializers.Serializer):
    """Serializer for creating users."""

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(
        max_length=150, required=False, allow_blank=True
    )
    last_name = serializers.CharField(
        max_length=150, required=False, allow_blank=True
    )
    role = serializers.ChoiceField(
        choices=User.Role.choices,
        default=User.Role.USER,
        required=False,
    )

    def validate_email(self, value: str) -> str:
        """Validate email is lowercase.

        Args:
            value: Email address

        Returns:
            Lowercase email
        """
        return value.lower().strip()


class UserUpdateSerializer(serializers.Serializer):
    """Serializer for updating users."""

    first_name = serializers.CharField(max_length=150, required=False)
    last_name = serializers.CharField(max_length=150, required=False)
    role = serializers.ChoiceField(choices=User.Role.choices, required=False)


class ChangePasswordSerializer(serializers.Serializer):
    """Serializer for changing password."""

    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, min_length=8)


class UserDetailSerializer(serializers.ModelSerializer[User]):
    """Detailed serializer for User model."""

    full_name = serializers.CharField(read_only=True)
    is_admin = serializers.SerializerMethodField()
    is_manager = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "full_name",
            "role",
            "is_active",
            "is_staff",
            "email_verified",
            "is_admin",
            "is_manager",
            "last_login",
            "last_login_ip",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "is_staff",
            "email_verified",
            "last_login",
            "last_login_ip",
            "created_at",
            "updated_at",
        ]

    def get_is_admin(self, obj: User) -> bool:
        """Get is_admin property.

        Args:
            obj: User instance

        Returns:
            True if user is admin
        """
        return obj.is_admin()

    def get_is_manager(self, obj: User) -> bool:
        """Get is_manager property.

        Args:
            obj: User instance

        Returns:
            True if user is manager
        """
        return obj.is_manager()
