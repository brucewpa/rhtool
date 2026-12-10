from celery import shared_task

from apps.integracoes.application.enviar_evento import atualizar_processamento


@shared_task
def consultar_eventos_em_processamento() -> int:
    return atualizar_processamento()
