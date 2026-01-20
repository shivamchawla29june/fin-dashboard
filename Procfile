web: cd backend && gunicorn config.wsgi:application --config gunicorn.conf.py
worker: cd backend && celery -A config worker -l info
beat: cd backend && celery -A config beat -l info
release: cd backend && python manage.py migrate