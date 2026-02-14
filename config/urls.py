"""Root URL configuration."""

from django.conf import settings
from django.contrib import admin
from django.http import HttpRequest, JsonResponse
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


def health_check(request: HttpRequest) -> JsonResponse:
    """Health check endpoint.

    Args:
        request: HTTP request

    Returns:
        JSON response with health status
    """
    return JsonResponse(
        {"status": "healthy", "service": "enterprise-django-backend"}
    )


def metrics(request: HttpRequest) -> JsonResponse:
    """Prometheus metrics endpoint.

    Args:
        request: HTTP request

    Returns:
        JSON response with basic metrics
    """
    if not settings.ENABLE_PROMETHEUS_METRICS:
        return JsonResponse({"error": "Metrics disabled"}, status=404)

    # In production, use prometheus_client library
    return JsonResponse(
        {
            "metrics": {
                "requests_total": 0,
                "requests_duration_seconds": 0,
            }
        }
    )


urlpatterns = [
    # Admin
    path("admin/", admin.site.urls),
    # Health and metrics
    path("api/health/", health_check, name="health-check"),
    path("api/metrics/", metrics, name="metrics"),
    # API Documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    # JWT Authentication
    path(
        "api/auth/token/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair",
    ),
    path(
        "api/auth/token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh",
    ),
    # App URLs
    path("api/v1/users/", include("apps.users.api.urls")),
    path("api/v1/auth/", include("apps.authentication.api.urls")),
]

# Debug toolbar in development
if settings.DEBUG:
    try:
        import debug_toolbar

        urlpatterns = [
            path("__debug__/", include(debug_toolbar.urls)),
        ] + urlpatterns
    except ImportError:
        pass
