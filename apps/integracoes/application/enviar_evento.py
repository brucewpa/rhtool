"""Envia (ou prepara no copiloto) um evento do eSocial."""

from __future__ import annotations

from apps.integracoes import container
from apps.integracoes.domain.evento_esocial import EventoESocial, StatusEvento, TipoEvento
from apps.integracoes.infrastructure.repositories import EventoESocialRepository
from shared.infra.tenancy.context import com_acesso_total, usando_tenant


def registrar_e_enviar(
    tipo: TipoEvento, referencia_id: int, payload: dict, *, via_webservice: bool
) -> EventoESocial:
    repo = EventoESocialRepository()
    evento = EventoESocial(tipo=tipo, referencia_id=referencia_id, payload=payload)

    if via_webservice:
        protocolo = container.esocial().enviar(evento)
        evento.marcar_enviado(protocolo)
    else:
        # Doméstico: o usuário lança no gov.br seguindo o roteiro do copiloto
        evento.transicionar(StatusEvento.AGUARDANDO_USUARIO)
    return repo.salvar(evento)


def atualizar_processamento() -> int:
    """Chamado pela task periódica: busca recibos de lotes já enviados."""
    repo = EventoESocialRepository()
    gateway = container.esocial()
    atualizados = 0
    with com_acesso_total():
        pendentes = repo.em_processamento()
    for empregador_id, evento in pendentes:
        resultado = gateway.consultar(evento.protocolo)
        if not resultado.processado:
            continue
        if evento.status == StatusEvento.ENVIADO:
            evento.transicionar(StatusEvento.PROCESSANDO)
        if resultado.erro:
            evento.marcar_rejeitado(resultado.erro)
        else:
            evento.marcar_aceito(resultado.recibo)
        with usando_tenant(empregador_id):
            repo.salvar(evento)
        atualizados += 1
    return atualizados
