"""Auth API URLs."""

from rest_framework.routers import DefaultRouter

from apps.authentication.api.views import APIKeyViewSet

router = DefaultRouter()
router.register(r"api-keys", APIKeyViewSet, basename="api-key")

urlpatterns = router.urls
