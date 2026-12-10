from datetime import timedelta

from celery import shared_task
from django.utils import timezone

from apps.integracoes import container
from apps.obrigacoes.infrastructure.models import Obrigacao
from shared.infra.tenancy.context import com_acesso_total


@shared_task
def enviar_lembretes_do_dia() -> int:
    """Avisa 3 dias antes do vencimento. TODO: buscar celular dos membros do empregador."""
    alvo = timezone.localdate() + timedelta(days=3)
    with com_acesso_total():
        pendentes = list(Obrigacao.todos.filter(vencimento=alvo, status=Obrigacao.Status.PENDENTE))
    for o in pendentes:
        container.mensageria().enviar("", f"Lembrete: {o.get_tipo_display()} vence em {o.vencimento:%d/%m}")
    return len(pendentes)
