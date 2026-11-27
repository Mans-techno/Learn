from django.conf import settings
from django.core.mail import send_mail


def send_confirmation_email(token):
    send_mail(
        subject='Подтвердите email',
        message=f'Перейдите по ссылке для регистрации: {settings.SITE_URL}/api/accounts/confirm/{token.token}/',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[token.user.email]
    )
