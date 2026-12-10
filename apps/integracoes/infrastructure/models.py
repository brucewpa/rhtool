from django.db import models

from apps.integracoes.domain.evento_esocial import StatusEvento, TipoEvento
from shared.infra.tenancy.models import TenantModel


class EventoESocialModel(TenantModel):
    tipo = models.CharField(max_length=10, choices=[(t.value, t.value) for t in TipoEvento])
    referencia_id = models.BigIntegerField()
    payload = models.JSONField(default=dict)
    status = models.CharField(
        max_length=30,
        choices=[(s.value, s.value) for s in StatusEvento],
        default=StatusEvento.RASCUNHO,
    )
    protocolo = models.CharField(max_length=60, blank=True)
    recibo = models.CharField(max_length=60, blank=True)
    motivo_rejeicao = models.TextField(blank=True)
    historico = models.JSONField(default=list)

    class Meta:
        db_table = "integracoes_evento_esocial"
        verbose_name = "evento do eSocial"
        verbose_name_plural = "eventos do eSocial"
        indexes = [models.Index(fields=["status"])]
