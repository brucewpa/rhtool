from django.db import models

from shared.infra.tenancy.models import TenantModel


class EscalaModel(TenantModel):
    class Status(models.TextChoices):
        RASCUNHO = "rascunho"
        PUBLICADA = "publicada"

    empregado_id = models.BigIntegerField(db_index=True)  # id do contexto pessoas (sem FK entre contextos)
    nome = models.CharField(max_length=100)
    valida_a_partir = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.RASCUNHO)

    class Meta:
        db_table = "escalas_escala"
        verbose_name = "escala"


class TurnoModel(TenantModel):
    escala = models.ForeignKey(EscalaModel, on_delete=models.CASCADE, related_name="turnos")
    dia_semana = models.PositiveSmallIntegerField()
    inicio = models.TimeField()
    fim = models.TimeField()
    intervalo_minutos = models.PositiveSmallIntegerField(default=60)

    class Meta:
        db_table = "escalas_turno"


class MarcacaoPonto(TenantModel):
    class Tipo(models.TextChoices):
        ENTRADA = "entrada"
        INICIO_INTERVALO = "inicio_intervalo"
        FIM_INTERVALO = "fim_intervalo"
        SAIDA = "saida"

    empregado_id = models.BigIntegerField(db_index=True)
    momento = models.DateTimeField()
    tipo = models.CharField(max_length=20, choices=Tipo.choices)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    ajuste_justificativa = models.TextField(blank=True)
    ajuste_aprovado = models.BooleanField(null=True)

    class Meta:
        db_table = "escalas_marcacao_ponto"
        verbose_name = "marcação de ponto"
        verbose_name_plural = "marcações de ponto"
