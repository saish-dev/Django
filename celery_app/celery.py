"""Celery configuration for enterprise Django backend."""

import os

from celery import Celery
from celery.schedules import crontab

# Set default Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")

app = Celery("enterprise_backend")

# Load configuration from Django settings
app.config_from_object("django.conf:settings", namespace="CELERY")

# Auto-discover tasks from all installed apps
app.autodiscover_tasks()

# Celery Beat schedule for periodic tasks
app.conf.beat_schedule = {
    "cleanup-inactive-users": {
        "task": "apps.users.tasks.user_tasks.cleanup_inactive_users",
        "schedule": crontab(hour=2, minute=0),  # Run daily at 2 AM
    },
}


@app.task(bind=True)
def debug_task(self: Celery) -> str:
    """Debug task for testing Celery.

    Args:
        self: Celery app instance

    Returns:
        Debug message
    """
    return f"Request: {self.request!r}"
