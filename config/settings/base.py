"""Configurações comuns a todos os ambientes.

Cada ambiente (dev, test, prod) importa daqui e muda só o necessário.
"""

from pathlib import Path

import environ

BASE_DIR = Path(__file__).resolve().parent.parent.parent
env = environ.Env()
environ.Env.read_env(BASE_DIR / ".env")

SECRET_KEY = env("DJANGO_SECRET_KEY", default="dev-inseguro")
DEBUG = env.bool("DJANGO_DEBUG", default=False)
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS", default=["localhost", "127.0.0.1"])

DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

# Infraestrutura compartilhada (multi-tenant, outbox, auditoria)
SHARED_APPS = [
    "shared.infra.tenancy",
    "shared.infra.outbox",
]

# Um app por contexto de negócio (bounded context do DDD)
DOMAIN_APPS = [
    "apps.empregadores",  # conta do cliente = tenant
    "apps.pessoas",  # empregados e admissão
    "apps.escalas",  # escalas, jornada e ponto
    "apps.folha",  # folha, férias, 13º, rescisão
    "apps.obrigacoes",  # guias, prazos e calendário
    "apps.integracoes",  # eSocial, FGTS Digital, Pix, WhatsApp
]

INSTALLED_APPS = DJANGO_APPS + SHARED_APPS + DOMAIN_APPS

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # Depois da autenticação: descobre o tenant e ativa o RLS no Postgres
    "shared.infra.tenancy.middleware.TenantMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

DATABASES = {
    "default": env.db("DATABASE_URL", default="postgres://hrtool:hrtool@localhost:5432/hrtool"),
}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

# Celery
CELERY_BROKER_URL = env("CELERY_BROKER_URL", default="redis://localhost:6379/0")
CELERY_TIMEZONE = TIME_ZONE
CELERY_TASK_ACKS_LATE = True
CELERY_BEAT_SCHEDULE = {
    "outbox-despachar": {
        "task": "shared.infra.outbox.tasks.despachar_pendentes",
        "schedule": 30.0,  # segundos
    },
    "esocial-consultar-lotes": {
        "task": "apps.integracoes.tasks.consultar_eventos_em_processamento",
        "schedule": 60.0 * 5,
    },
    "obrigacoes-lembretes-diarios": {
        "task": "apps.obrigacoes.tasks.enviar_lembretes_do_dia",
        "schedule": 60.0 * 60 * 24,
    },
}

# Integrações
ESOCIAL_AMBIENTE = env("ESOCIAL_AMBIENTE", default="restrita")
INTEGRACOES_MODO = env("INTEGRACOES_MODO", default="fake")  # "fake" | "real"
