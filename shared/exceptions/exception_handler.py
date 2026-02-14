"""Centralized exception handler for Django REST Framework."""

from typing import Any

from django.core.exceptions import PermissionDenied
from django.http import Http404
from rest_framework import status
from rest_framework.exceptions import APIException
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler

from shared.exceptions.exceptions import (
    ApplicationError,
    AuthenticationError,
    AuthorizationError,
    ConflictError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)


def custom_exception_handler(
    exc: Exception, context: dict[str, Any]
) -> Response | None:
    """Custom exception handler for DRF.

    Maps custom exceptions to appropriate HTTP responses with
    consistent error format.

    Args:
        exc: The exception that was raised
        context: Context information about the exception

    Returns:
        Response with error details or None to use default handler
    """
    # Call DRF's default exception handler first
    response = drf_exception_handler(exc, context)

    # Handle custom application exceptions
    if isinstance(exc, ValidationError):
        return Response(
            {
                "error": {
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.context,
                }
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    if isinstance(exc, AuthenticationError):
        return Response(
            {
                "error": {
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.context,
                }
            },
            status=status.HTTP_401_UNAUTHORIZED,
        )

    if isinstance(exc, AuthorizationError):
        return Response(
            {
                "error": {
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.context,
                }
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    if isinstance(exc, NotFoundError):
        return Response(
            {
                "error": {
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.context,
                }
            },
            status=status.HTTP_404_NOT_FOUND,
        )

    if isinstance(exc, ConflictError):
        return Response(
            {
                "error": {
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.context,
                }
            },
            status=status.HTTP_409_CONFLICT,
        )

    if isinstance(exc, RateLimitError):
        return Response(
            {
                "error": {
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.context,
                }
            },
            status=status.HTTP_429_TOO_MANY_REQUESTS,
        )

    if isinstance(exc, ApplicationError):
        return Response(
            {
                "error": {
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.context,
                }
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    # Handle Django's built-in exceptions
    if isinstance(exc, Http404):
        return Response(
            {
                "error": {
                    "code": "NOT_FOUND",
                    "message": "Resource not found",
                    "details": {},
                }
            },
            status=status.HTTP_404_NOT_FOUND,
        )

    if isinstance(exc, PermissionDenied):
        return Response(
            {
                "error": {
                    "code": "PERMISSION_DENIED",
                    "message": "Permission denied",
                    "details": {},
                }
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    # Return the default response for other exceptions
    return response
