"""User signals."""

from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.users.models.user import User
from apps.users.tasks.user_tasks import send_welcome_email


@receiver(post_save, sender=User)
def user_post_save(
    sender: type[User],
    instance: User,
    created: bool,
    **kwargs: object,
) -> None:
    """Handle user post-save signal.

    Args:
        sender: Model class
        instance: User instance
        created: Whether this is a new user
        **kwargs: Additional signal kwargs
    """
    if created:
        # Send welcome email asynchronously
        send_welcome_email.delay(str(instance.id))
