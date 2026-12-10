from django.db import models

from apps.pessoas.domain.entidades import SituacaoEmpregado
from shared.infra.tenancy.models import TenantModel


class EmpregadoModel(TenantModel):
    nome = models.CharField(max_length=200)
    cpf = models.CharField(max_length=11)
    cargo = models.CharField(max_length=120)
    salario = models.DecimalField(max_digits=12, decimal_places=2)
    jornada_semanal_horas = models.PositiveSmallIntegerField()
    data_inicio = models.DateField()
    celular = models.CharField(max_length=20, blank=True)
    situacao = models.CharField(
        max_length=20,
        choices=[(s.value, s.name.replace("_", " ").title()) for s in SituacaoEmpregado],
        default=SituacaoEmpregado.PRE_ADMISSAO,
    )

    class Meta:
        db_table = "pessoas_empregado"
        verbose_name = "empregado"
        constraints = [models.UniqueConstraint(fields=["empregador", "cpf"], name="cpf_unico_por_empregador")]

    def __str__(self) -> str:
        return self.nome
