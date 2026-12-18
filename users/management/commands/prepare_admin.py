import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Создаёт администратора один раз при первом запуске на сервере.'

    def handle(self, *args, **options):
        username = os.getenv('DJANGO_SUPERUSER_USERNAME')
        password = os.getenv('DJANGO_SUPERUSER_PASSWORD')
        if not username or not password:
            return
        users = get_user_model().objects
        if not users.filter(username=username).exists():
            users.create_superuser(username=username, password=password)
        elif not users.filter(username=username, is_superuser=True).exists():
            raise CommandError('Это имя уже занято обычным пользователем.')
