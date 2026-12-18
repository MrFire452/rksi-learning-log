# Учебный журнал

Личные темы и записи. Создайте тему на странице /topics/, добавьте запись и отредактируйте её. Другой пользователь при переходе по ссылке на тему получит 404.

Учебная работа РКСИ · Python 3.12 · Django 5.2 · Bootstrap 4

## Локальный запуск

В каталоге с manage.py создайте окружение.

```sh
python -m venv .venv
```

В PowerShell выполните `.venv\Scripts\Activate.ps1`, в Linux — `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ и зарегистрируйтесь. Для проверки прав используйте два разных аккаунта.

## Тесты

```sh
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

## Docker Compose

Скопируйте .env.example в .env и задайте собственный DJANGO_SECRET_KEY.
Ключ можно получить командой `python -c "import secrets; print(secrets.token_urlsafe(50))"`.

```sh
docker compose up -d --build
docker compose exec web python manage.py createsuperuser
```

Миграции и сборка статики выполняются при старте. SQLite хранится на отдельном томе.

## Render и Neon

Создайте отдельный проект Neon во Франкфурте. В Render выберите New → Blueprint, подключите репозиторий и укажите в DATABASE_URL строку подключения PostgreSQL из Neon с SSL. Для каждого приложения используйте собственную базу. Параметры сервиса заданы в render.yaml. После запуска проверьте главную страницу и /healthz/.

| Переменная | Назначение |
|---|---|
| DJANGO_SECRET_KEY | Случайный секрет для сервера, Render создаёт автоматически |
| DJANGO_DEBUG | На сервере False |
| DJANGO_ALLOWED_HOSTS | Имена хостов через запятую, домен Render добавляется автоматически |
| DJANGO_CSRF_TRUSTED_ORIGINS | Доверенные адреса со схемой через запятую |
| DJANGO_USE_HTTPS | True для защищённых cookie при HTTPS |
| DATABASE_URL | Строка PostgreSQL, обязательна на Render |
| SQLITE_PATH | Локальный путь к SQLite при отсутствии DATABASE_URL |
| APP_BIND_IP, APP_PORT | Адрес и порт Docker Compose |
| PORT | Внутренний порт Render |
| DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_PASSWORD | Создание администратора при первом старте. Задайте в Render, после создания удалите обе переменные |

Секреты и файлы базы данных в репозиторий не добавляйте.
