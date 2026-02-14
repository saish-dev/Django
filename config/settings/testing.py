"""Testing settings."""

from config.settings.base import *  # noqa: F403

DEBUG = True

# Use in-memory SQLite for faster tests
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}


# Disable migrations for faster tests
class DisableMigrations:
    """Disable migrations during tests."""

    def __contains__(self, item: str) -> bool:
        """Check if item is in migrations."""
        return True

    def __getitem__(self, item: str) -> None:
        """Get migration for item."""
        return None


MIGRATION_MODULES = DisableMigrations()

# Use MD5 password hasher for faster tests
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.MD5PasswordHasher",
]

# Disable throttling in tests
REST_FRAMEWORK["DEFAULT_THROTTLE_CLASSES"] = []  # noqa: F405

# Use console email backend in tests
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

# Disable Celery eager mode for tests
CELERY_TASK_ALWAYS_EAGER = True
CELERY_TASK_EAGER_PROPAGATES = True
