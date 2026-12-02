from celery import shared_task
from django.contrib.auth import get_user_model
from django.core.mail import send_mail


@shared_task
def send_welcome_email(user_id):
    user = get_user_model().objects.get(pk=user_id)

    if user.email:
        name = user.display_name or user.username
        send_mail(
            "Добре дошъл в BrigadaUSA",
            f"Здравей, {name}! Профилът ти е създаден.",
            None,
            [user.email],
        )
