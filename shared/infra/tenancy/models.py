"""Model base para toda tabela que pertence a um cliente (tenant)."""

from django.db import models

from shared.infra.tenancy.context import tenant_atual


class TenantQuerySet(models.QuerySet):
    def do_tenant_atual(self):
        tid = tenant_atual()
        return self.filter(empregador_id=tid) if tid is not None else self.none()


class TenantManager(models.Manager.from_queryset(TenantQuerySet)):  # type: ignore[misc]
    """`Model.objects` já vem filtrado pelo tenant atual."""

    def get_queryset(self):
        return super().get_queryset().do_tenant_atual()


class TenantModel(models.Model):
    empregador = models.ForeignKey(
        "empregadores.Empregador", on_delete=models.PROTECT, related_name="+", editable=False
    )
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    objects = TenantManager()
    todos = models.Manager()  # noqa: DJ012 - sem filtro: só para admin, workers e migrações

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.empregador_id:
            self.empregador_id = tenant_atual()
        super().save(*args, **kwargs)
