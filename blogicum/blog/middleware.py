from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from django.utils import timezone


class TimezoneMiddleware:
    """Включает часовой пояс пользователя из cookie (его ставит браузер)."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            timezone.activate(ZoneInfo(request.COOKIES.get('timezone', '')))
        except (ZoneInfoNotFoundError, ValueError):
            # Нет cookie или пояс неизвестен — пояс из settings.py.
            timezone.deactivate()
        return self.get_response(request)
