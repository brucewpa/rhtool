from django.apps import AppConfig


class OutboxConfig(AppConfig):
    name = "shared.infra.outbox"
    label = "outbox"
    verbose_name = "Outbox (eventos a despachar)"
