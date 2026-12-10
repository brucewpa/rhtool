from django.conf import settings
from django.db import models

from apps.empregadores.domain.tipos import TipoEmpregador


class Empregador(models.Model):
    """O tenant. Não herda TenantModel porque ele próprio é o tenant."""

    nome = models.CharField(max_length=200)
    tipo = models.CharField(max_length=20, choices=[(t.value, t.name.title()) for t in TipoEmpregador])
    documento = models.CharField("CPF ou CNPJ", max_length=14, unique=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "empregadores"

    def __str__(self) -> str:
        return self.nome


class Membro(models.Model):
    class Papel(models.TextChoices):
        DONO = "dono"
        GESTOR = "gestor"
        CONTADOR = "contador"

    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    empregador = models.ForeignKey(Empregador, on_delete=models.CASCADE, related_name="membros")
    papel = models.CharField(max_length=20, choices=Papel.choices, default=Papel.DONO)

    class Meta:
        unique_together = [("usuario", "empregador")]

    def __str__(self) -> str:
        return f"{self.usuario} @ {self.empregador} ({self.papel})"
