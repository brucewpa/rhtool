"""Testes rodam em SQLite em memória para não depender de Docker.

Testes de RLS/Postgres ficam marcados com @pytest.mark.postgres e usam o banco real.
"""

from .base import *  # noqa: F401,F403

DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
CELERY_TASK_ALWAYS_EAGER = True
INTEGRACOES_MODO = "fake"
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
