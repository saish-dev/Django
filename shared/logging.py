"""Structured JSON logging configuration.

Provides structured logging with request context for better observability.
"""

import logging
from typing import Any

from django.http import HttpRequest


class StructuredFormatter(logging.Formatter):
    """JSON formatter for structured logging."""

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON.

        Args:
            record: Log record to format

        Returns:
            JSON-formatted log string
        """
        import json
        from datetime import datetime

        log_data: dict[str, Any] = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        # Add request ID if available
        if hasattr(record, "request_id"):
            log_data["request_id"] = record.request_id

        # Add exception info if present
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        # Add extra fields
        if hasattr(record, "extra_data"):
            log_data["extra"] = record.extra_data

        return json.dumps(log_data)


class RequestContextFilter(logging.Filter):
    """Add request context to log records."""

    def __init__(self, request: HttpRequest | None = None) -> None:
        """Initialize filter.

        Args:
            request: HTTP request to extract context from
        """
        super().__init__()
        self.request = request

    def filter(self, record: logging.LogRecord) -> bool:
        """Add request context to log record.

        Args:
            record: Log record to enhance

        Returns:
            Always True to allow the record
        """
        if self.request and hasattr(self.request, "request_id"):
            record.request_id = self.request.request_id  # type: ignore[attr-defined]

        return True


def get_logger(
    name: str, request: HttpRequest | None = None
) -> logging.Logger:
    """Get a logger with request context.

    Args:
        name: Logger name
        request: Optional HTTP request for context

    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)

    if request:
        logger.addFilter(RequestContextFilter(request))

    return logger
