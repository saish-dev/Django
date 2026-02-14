"""User-related Celery tasks."""

from typing import Any

from celery import shared_task

from apps.users.services.user_service import UserService


@shared_task(bind=True, max_retries=3)
def send_welcome_email(self: Any, user_id: str) -> dict[str, str]:
    """Send welcome email to new user.

    Args:
        self: Task instance
        user_id: User UUID as string

    Returns:
        Task result dictionary
    """
    import uuid

    try:
        user_service = UserService()
        user = user_service.get_user_by_id(uuid.UUID(user_id))

        # TODO: Implement actual email sending
        # For now, just log
        print(f"Sending welcome email to {user.email}")

        return {"status": "success", "user_email": user.email}
    except Exception as exc:
        # Retry on failure
        raise self.retry(exc=exc, countdown=60)


@shared_task
def cleanup_inactive_users() -> dict[str, int]:
    """Cleanup inactive users (periodic task).

    Returns:
        Task result dictionary with count
    """
    # TODO: Implement cleanup logic
    # For now, just return
    return {"status": "success", "deleted_count": 0}


@shared_task
def send_password_reset_email(
    user_id: str, reset_token: str
) -> dict[str, str]:
    """Send password reset email.

    Args:
        user_id: User UUID as string
        reset_token: Password reset token

    Returns:
        Task result dictionary
    """
    import uuid

    user_service = UserService()
    user = user_service.get_user_by_id(uuid.UUID(user_id))

    # TODO: Implement actual email sending
    print(
        f"Sending password reset email to {user.email} with token {reset_token}"
    )

    return {"status": "success", "user_email": user.email}
