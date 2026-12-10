"""Worker do outbox: roda a cada 30 s pelo Celery Beat (ver settings.CELERY_BEAT_SCHEDULE)."""

from celery import shared_task
from django.db import transaction
from django.utils import timezone

from shared.infra.outbox.models import MensagemOutbox
from shared.infra.outbox.service import handlers_de
from shared.infra.tenancy.context import com_acesso_total, usando_tenant

MAX_TENTATIVAS = 10


@shared_task
def despachar_pendentes(lote: int = 100) -> int:
    processadas = 0
    with com_acesso_total(), transaction.atomic():
        pendentes = list(
            MensagemOutbox.objects.select_for_update(skip_locked=True)
            .filter(status=MensagemOutbox.Status.PENDENTE)
            .order_by("criado_em")[:lote]
        )
    for msg in pendentes:
        despachar(msg)
        processadas += 1
    return processadas


def despachar(msg: MensagemOutbox) -> None:
    try:
        with usando_tenant(msg.empregador_id), transaction.atomic():
            for handler in handlers_de(msg.tipo):
                handler(msg.payload)
        msg.status = MensagemOutbox.Status.PROCESSADA
        msg.processado_em = timezone.now()
    except Exception as exc:  # noqa: BLE001 - registra e tenta de novo depois
        msg.tentativas += 1
        msg.ultimo_erro = repr(exc)
        if msg.tentativas >= MAX_TENTATIVAS:
            msg.status = MensagemOutbox.Status.FALHOU
    msg.save()
