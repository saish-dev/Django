"""User API URLs."""

from django.urls import path
from rest_framework.routers import DefaultRouter

from apps.users.api.views import UserViewSet

router = DefaultRouter()
router.register(r"", UserViewSet, basename="user")

urlpatterns = router.urls
