"""Request ID middleware for distributed tracing.

Adds a unique request ID to each request for correlation across services.
"""

import uuid
from typing import Callable

from django.http import HttpRequest, HttpResponse


class RequestIDMiddleware:
    """Middleware to add unique request ID to each request.

    The request ID can be used for:
    - Distributed tracing
    - Log correlation
    - Debugging
    """

    def __init__(
        self, get_response: Callable[[HttpRequest], HttpResponse]
    ) -> None:
        """Initialize middleware.

        Args:
            get_response: Next middleware or view in the chain
        """
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        """Process request and add request ID.

        Args:
            request: The HTTP request

        Returns:
            HTTP response with request ID header
        """
        # Get request ID from header or generate new one
        request_id = request.META.get("HTTP_X_REQUEST_ID", str(uuid.uuid4()))

        # Store request ID on request object
        request.request_id = request_id  # type: ignore[attr-defined]

        # Process request
        response = self.get_response(request)

        # Add request ID to response headers
        response["X-Request-ID"] = request_id

        return response
