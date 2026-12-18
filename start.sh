#!/bin/sh
set -eu
python manage.py collectstatic --noinput --verbosity 0
python manage.py migrate --noinput
python manage.py prepare_admin
exec gunicorn "$1" --bind "0.0.0.0:${PORT:-8000}" --workers 1 --threads 3 --timeout 90
