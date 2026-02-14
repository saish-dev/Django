"""Factory Boy factories for test data."""

import factory
from factory.django import DjangoModelFactory

from apps.users.models.user import User


class UserFactory(DjangoModelFactory):
    """Factory for User model."""

    class Meta:
        model = User

    email = factory.Sequence(lambda n: f"user{n}@example.com")
    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    role = User.Role.USER
    is_active = True
    email_verified = False

    @classmethod
    def _create(
        cls, model_class: type[User], *args: object, **kwargs: object
    ) -> User:
        """Override create to use create_user method.

        Args:
            model_class: User model class
            *args: Positional arguments
            **kwargs: Keyword arguments

        Returns:
            Created user instance
        """
        password = kwargs.pop("password", "testpass123")
        return model_class.objects.create_user(password=password, **kwargs)  # type: ignore[arg-type]


class AdminUserFactory(UserFactory):
    """Factory for admin users."""

    role = User.Role.ADMIN
    is_staff = True
    is_superuser = True
