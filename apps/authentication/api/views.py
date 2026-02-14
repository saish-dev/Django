"""Auth API views."""

from rest_framework import status, viewsets
from rest_framework.permissions import IsAdminUser
from rest_framework.request import Request
from rest_framework.response import Response

from apps.authentication.api.serializers import (
    APIKeyCreateSerializer,
    APIKeySerializer,
)
from apps.authentication.models.api_key import APIKey


class APIKeyViewSet(viewsets.ModelViewSet):
    """ViewSet for API Key operations."""

    queryset = APIKey.objects.all()
    serializer_class = APIKeySerializer
    permission_classes = [IsAdminUser]

    def create(self, request: Request) -> Response:
        """Create a new API key.

        Args:
            request: HTTP request

        Returns:
            Response with created API key
        """
        serializer = APIKeyCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Generate API key
        key = APIKey.generate_key()

        # Create API key instance
        api_key = APIKey.objects.create(
            key=key,
            **serializer.validated_data,
        )

        response_serializer = APIKeySerializer(api_key)
        return Response(
            response_serializer.data, status=status.HTTP_201_CREATED
        )
