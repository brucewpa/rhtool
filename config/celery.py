import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")

app = Celery("hrtool")
app.config_from_object("django.conf:settings", namespace="CELERY")
# Procura tasks.py em cada app e também no outbox compartilhado
app.autodiscover_tasks()
