from django.apps import AppConfig


class IntegracoesConfig(AppConfig):
    name = "apps.integracoes"
    verbose_name = "Integrações (eSocial, FGTS, Pix, WhatsApp)"

    def ready(self) -> None:
        # Registra os handlers do outbox
        from apps.integracoes import handlers  # noqa: F401
