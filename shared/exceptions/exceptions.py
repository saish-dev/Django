"""Custom exception hierarchy for the application."""

from typing import Any


class ApplicationError(Exception):
    """Base exception for all application errors."""

    def __init__(
        self, message: str, code: str | None = None, **kwargs: Any
    ) -> None:
        """Initialize application error.

        Args:
            message: Human-readable error message
            code: Machine-readable error code
            **kwargs: Additional error context
        """
        self.message = message
        self.code = code or self.__class__.__name__
        self.context = kwargs
        super().__init__(message)


class ValidationError(ApplicationError):
    """Raised when data validation fails."""

    pass


class AuthenticationError(ApplicationError):
    """Raised when authentication fails."""

    pass


class AuthorizationError(ApplicationError):
    """Raised when user lacks required permissions."""

    pass


class NotFoundError(ApplicationError):
    """Raised when a requested resource is not found."""

    pass


class ConflictError(ApplicationError):
    """Raised when an operation conflicts with existing state."""

    pass


class RateLimitError(ApplicationError):
    """Raised when rate limit is exceeded."""

    pass


class ExternalServiceError(ApplicationError):
    """Raised when an external service call fails."""

    pass


class DatabaseError(ApplicationError):
    """Raised when a database operation fails."""

    pass
