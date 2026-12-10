"""Máquina de estados de um evento do eSocial (Python puro)."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from shared.domain.errors import TransicaoInvalida


class TipoEvento(StrEnum):
    S2200 = "S-2200"  # admissão
    S2206 = "S-2206"  # alteração contratual (ex.: nova jornada da 6x1)
    S2230 = "S-2230"  # afastamento (inclui férias)
    S2299 = "S-2299"  # desligamento
    S1200 = "S-1200"  # remuneração (folha)
    S1210 = "S-1210"  # pagamentos


class StatusEvento(StrEnum):
    RASCUNHO = "rascunho"
    AGUARDANDO_USUARIO = "aguardando_usuario"  # copiloto: doméstico lança no gov.br
    ENVIADO = "enviado"
    PROCESSANDO = "processando"
    ACEITO = "aceito"
    REJEITADO = "rejeitado"


TRANSICOES: dict[StatusEvento, set[StatusEvento]] = {
    StatusEvento.RASCUNHO: {StatusEvento.ENVIADO, StatusEvento.AGUARDANDO_USUARIO},
    StatusEvento.AGUARDANDO_USUARIO: {StatusEvento.ACEITO},
    StatusEvento.ENVIADO: {StatusEvento.PROCESSANDO, StatusEvento.REJEITADO},
    StatusEvento.PROCESSANDO: {StatusEvento.ACEITO, StatusEvento.REJEITADO},
    StatusEvento.REJEITADO: {StatusEvento.RASCUNHO},  # corrige e reenvia
    StatusEvento.ACEITO: set(),
}


@dataclass(slots=True)
class EventoESocial:
    tipo: TipoEvento
    referencia_id: int  # ex.: id do empregado
    payload: dict
    status: StatusEvento = StatusEvento.RASCUNHO
    protocolo: str = ""
    recibo: str = ""
    motivo_rejeicao: str = ""
    historico: list[str] = field(default_factory=list)
    id: int | None = None

    def transicionar(self, novo: StatusEvento, detalhe: str = "") -> None:
        if novo not in TRANSICOES[self.status]:
            raise TransicaoInvalida(f"Evento {self.tipo} não pode ir de {self.status} para {novo}")
        self.historico.append(f"{self.status} -> {novo} {detalhe}".strip())
        self.status = novo

    def marcar_enviado(self, protocolo: str) -> None:
        self.protocolo = protocolo
        self.transicionar(StatusEvento.ENVIADO, protocolo)

    def marcar_aceito(self, recibo: str) -> None:
        self.recibo = recibo
        self.transicionar(StatusEvento.ACEITO, recibo)

    def marcar_rejeitado(self, motivo: str) -> None:
        self.motivo_rejeicao = motivo
        self.transicionar(StatusEvento.REJEITADO, motivo)
