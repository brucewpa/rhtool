from django.db import models

from apps.obrigacoes.domain.calendario import TipoGuia
from shared.infra.tenancy.models import TenantModel


class Obrigacao(TenantModel):
    class Status(models.TextChoices):
        PENDENTE = "pendente"
        PAGA = "paga"
        ATRASADA = "atrasada"

    tipo = models.CharField(max_length=30, choices=[(t.value, t.value) for t in TipoGuia])
    competencia = models.DateField()
    vencimento = models.DateField(db_index=True)
    valor_calculado = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    valor_governo = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Valor da guia emitida pelo governo, para conferência",
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDENTE)

    class Meta:
        db_table = "obrigacoes_obrigacao"
        verbose_name = "obrigação"
        verbose_name_plural = "obrigações"
        constraints = [
            models.UniqueConstraint(fields=["empregador", "tipo", "competencia"], name="obrigacao_unica")
        ]
