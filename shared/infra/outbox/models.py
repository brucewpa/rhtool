from django.db import models


class MensagemOutbox(models.Model):
    """Evento gravado na MESMA transação da ação de negócio.

    Um worker (tasks.py) lê as pendentes e chama o handler registrado para o `tipo`.
    `chave_idempotencia` impede gravar o mesmo evento duas vezes.
    """

    class Status(models.TextChoices):
        PENDENTE = "pendente"
        PROCESSADA = "processada"
        FALHOU = "falhou"

    empregador_id = models.BigIntegerField(db_index=True)
    tipo = models.CharField(max_length=100)
    payload = models.JSONField()
    chave_idempotencia = models.CharField(max_length=200, unique=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDENTE)
    tentativas = models.PositiveIntegerField(default=0)
    ultimo_erro = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    processado_em = models.DateTimeField(null=True, blank=True)

    class Meta:
        indexes = [models.Index(fields=["status", "criado_em"])]
        verbose_name = "mensagem da outbox"
        verbose_name_plural = "mensagens da outbox"

    def __str__(self) -> str:
        return f"{self.tipo} [{self.status}]"
