import os
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent


def csv(name, default=''):
    return [s.strip() for s in os.getenv(name, default).split(',') if s.strip()]


DEBUG = os.getenv('DJANGO_DEBUG', 'True').lower() == 'true'
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY')
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured('Задайте DJANGO_SECRET_KEY на сервере')
    SECRET_KEY = 'django-insecure-only-for-local-development'

ALLOWED_HOSTS = csv('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1')
CSRF_TRUSTED_ORIGINS = csv('DJANGO_CSRF_TRUSTED_ORIGINS')
render_host = os.getenv('RENDER_EXTERNAL_HOSTNAME')
if render_host:
    ALLOWED_HOSTS.append(render_host)
    CSRF_TRUSTED_ORIGINS.append('https://' + render_host)
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = CSRF_COOKIE_SECURE = os.getenv('DJANGO_USE_HTTPS', 'False').lower() == 'true'
# Три приложения могут работать на одном IP с разными портами.
SESSION_COOKIE_NAME = 'learning_log_session'
CSRF_COOKIE_NAME = 'learning_log_csrf'

INSTALLED_APPS = [
    'django.contrib.admin', 'django.contrib.auth', 'django.contrib.contenttypes',
    'django.contrib.sessions', 'django.contrib.messages', 'django.contrib.staticfiles',
    'bootstrap4', 'users', 'learning_logs',
]
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
ROOT_URLCONF = 'learning_log.urls'
WSGI_APPLICATION = 'learning_log.wsgi.application'
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth',
        'django.contrib.messages.context_processors.messages',
    ]},
}]

if os.getenv('DATABASE_URL'):
    db = dj_database_url.config(conn_max_age=60, conn_health_checks=True)
    db['DISABLE_SERVER_SIDE_CURSORS'] = True
else:
    if render_host:
        raise ImproperlyConfigured('Подключите PostgreSQL через DATABASE_URL на Render')
    db = {'ENGINE': 'django.db.backends.sqlite3',
          'NAME': os.getenv('SQLITE_PATH', BASE_DIR / 'db.sqlite3')}
DATABASES = {'default': db}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.' + name} for name in (
        'UserAttributeSimilarityValidator', 'MinimumLengthValidator',
        'CommonPasswordValidator', 'NumericPasswordValidator',
    )
]
LOGIN_URL = 'users:login'
LOGIN_REDIRECT_URL = '/topics/'
LOGOUT_REDIRECT_URL = '/'
LANGUAGE_CODE = 'ru'
TIME_ZONE = 'Europe/Moscow'
USE_TZ = True
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
BOOTSTRAP4 = {
    'css_url': '/static/vendor/bootstrap.min.css',
    'javascript_url': '/static/vendor/bootstrap.bundle.min.js',
    'jquery_url': '/static/vendor/jquery.min.js',
}
