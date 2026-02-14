"""Custom DRF authentication classes."""

from typing import Any

from django.utils import timezone
from rest_framework import authentication
from rest_framework.request import Request

from apps.authentication.models.api_key import APIKey
from shared.exceptions.exceptions import AuthenticationError


class APIKeyAuthentication(authentication.BaseAuthentication):
    """API Key authentication class.

    Authenticates requests using API keys in the Authorization header.
    Format: Authorization: ApiKey <key>
    """

    keyword = "ApiKey"

    def authenticate(self, request: Request) -> tuple[Any, APIKey] | None:
        """Authenticate request using API key.

        Args:
            request: The request to authenticate

        Returns:
            Tuple of (user, auth) or None if not authenticated

        Raises:
            AuthenticationError: If authentication fails
        """
        auth_header = request.META.get("HTTP_AUTHORIZATION", "")

        if not auth_header:
            return None

        parts = auth_header.split()

        if len(parts) != 2 or parts[0] != self.keyword:
            return None

        key = parts[1]

        try:
            api_key = APIKey.objects.get(key=key, is_active=True)
        except APIKey.DoesNotExist:
            raise AuthenticationError("Invalid API key")

        if not api_key.is_valid():
            raise AuthenticationError("API key is expired or inactive")

        # Update last used timestamp
        api_key.last_used_at = timezone.now()
        api_key.save(update_fields=["last_used_at"])

        # Return None as user (API keys don't have associated users)
        # and the API key as the auth object
        return (None, api_key)

    def authenticate_header(self, request: Request) -> str:
        """Return authentication header.

        Args:
            request: The request

        Returns:
            Authentication header string
        """
        return self.keyword
