#!/bin/sh
set -eu
python manage.py migrate --noinput
python manage.py bootstrap_family
exec gunicorn atelier.wsgi:application --bind "0.0.0.0:${PORT:-8000}" --no-control-socket --workers 2 --timeout 60
