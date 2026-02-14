"""Pytest configuration and fixtures."""

import pytest
from rest_framework.test import APIClient

from apps.users.models.user import User


@pytest.fixture
def api_client() -> APIClient:
    """Create API client for testing.

    Returns:
        DRF API client instance
    """
    return APIClient()


@pytest.fixture
def user(db: None) -> User:
    """Create a test user.

    Args:
        db: Database fixture

    Returns:
        Test user instance
    """
    return User.objects.create_user(
        email="test@example.com",
        password="testpass123",
        first_name="Test",
        last_name="User",
    )


@pytest.fixture
def admin_user(db: None) -> User:
    """Create an admin test user.

    Args:
        db: Database fixture

    Returns:
        Admin user instance
    """
    return User.objects.create_superuser(
        email="admin@example.com",
        password="adminpass123",
        first_name="Admin",
        last_name="User",
    )


@pytest.fixture
def authenticated_client(api_client: APIClient, user: User) -> APIClient:
    """Create authenticated API client.

    Args:
        api_client: API client fixture
        user: User fixture

    Returns:
        Authenticated API client
    """
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def admin_client(api_client: APIClient, admin_user: User) -> APIClient:
    """Create admin authenticated API client.

    Args:
        api_client: API client fixture
        admin_user: Admin user fixture

    Returns:
        Admin authenticated API client
    """
    api_client.force_authenticate(user=admin_user)
    return api_client
