"""Integration tests for user API."""

import pytest
from rest_framework import status
from rest_framework.test import APIClient

from apps.users.models.user import User


@pytest.mark.integration
class TestUserAPI:
    """Test cases for User API endpoints."""

    def test_list_users_authenticated(
        self,
        authenticated_client: APIClient,
        user: User,
    ) -> None:
        """Test listing users as authenticated user.

        Args:
            authenticated_client: Authenticated API client
            user: User fixture
        """
        response = authenticated_client.get("/api/v1/users/")

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) >= 1

    def test_list_users_unauthenticated(self, api_client: APIClient) -> None:
        """Test listing users without authentication fails.

        Args:
            api_client: API client fixture
        """
        response = api_client.get("/api/v1/users/")

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_create_user(self, api_client: APIClient, db: None) -> None:
        """Test creating a new user.

        Args:
            api_client: API client fixture
            db: Database fixture
        """
        data = {
            "email": "newuser@example.com",
            "password": "securepass123",
            "first_name": "New",
            "last_name": "User",
        }

        response = api_client.post("/api/v1/users/", data)

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["email"] == "newuser@example.com"
        assert "password" not in response.data

    def test_get_user_detail(
        self,
        authenticated_client: APIClient,
        user: User,
    ) -> None:
        """Test getting user detail.

        Args:
            authenticated_client: Authenticated API client
            user: User fixture
        """
        response = authenticated_client.get(f"/api/v1/users/{user.id}/")

        assert response.status_code == status.HTTP_200_OK
        assert response.data["email"] == user.email

    def test_update_user(
        self,
        authenticated_client: APIClient,
        user: User,
    ) -> None:
        """Test updating user.

        Args:
            authenticated_client: Authenticated API client
            user: User fixture
        """
        data = {
            "first_name": "Updated",
            "last_name": "Name",
        }

        response = authenticated_client.put(f"/api/v1/users/{user.id}/", data)

        assert response.status_code == status.HTTP_200_OK
        assert response.data["first_name"] == "Updated"

    def test_delete_user(
        self,
        admin_client: APIClient,
        user: User,
    ) -> None:
        """Test deleting user.

        Args:
            admin_client: Admin API client
            user: User fixture
        """
        response = admin_client.delete(f"/api/v1/users/{user.id}/")

        assert response.status_code == status.HTTP_204_NO_CONTENT

    def test_get_current_user(
        self,
        authenticated_client: APIClient,
        user: User,
    ) -> None:
        """Test getting current user.

        Args:
            authenticated_client: Authenticated API client
            user: User fixture
        """
        response = authenticated_client.get("/api/v1/users/me/")

        assert response.status_code == status.HTTP_200_OK
        assert response.data["email"] == user.email

    def test_change_password(
        self,
        authenticated_client: APIClient,
        user: User,
    ) -> None:
        """Test changing password.

        Args:
            authenticated_client: Authenticated API client
            user: User fixture
        """
        data = {
            "old_password": "testpass123",
            "new_password": "newpass123",
        }

        response = authenticated_client.post(
            f"/api/v1/users/{user.id}/change_password/",
            data,
        )

        assert response.status_code == status.HTTP_200_OK
        assert "message" in response.data
