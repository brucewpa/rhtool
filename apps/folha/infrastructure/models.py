from django.db import models

from shared.infra.tenancy.models import TenantModel


class FolhaMensal(TenantModel):
    class Status(models.TextChoices):
        ABERTA = "aberta"
        CALCULADA = "calculada"
        CONFIRMADA = "confirmada"  # empregador revisou; vai ao eSocial

    competencia = models.DateField(help_text="Primeiro dia do mês")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ABERTA)

    class Meta:
        db_table = "folha_folha_mensal"
        verbose_name = "folha mensal"
        verbose_name_plural = "folhas mensais"
        constraints = [
            models.UniqueConstraint(fields=["empregador", "competencia"], name="uma_folha_por_mes")
        ]


class ItemFolha(TenantModel):
    """Uma rubrica (provento ou desconto) de um empregado na folha."""

    folha = models.ForeignKey(FolhaMensal, on_delete=models.CASCADE, related_name="itens")
    empregado_id = models.BigIntegerField(db_index=True)
    rubrica = models.CharField(max_length=50)  # ex.: salario, hora_extra_50, inss, vt
    descricao = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=12, decimal_places=2)
    regra_aplicada = models.CharField(max_length=100, help_text="Auditoria: qual regra/vigência gerou")

    class Meta:
        db_table = "folha_item"
