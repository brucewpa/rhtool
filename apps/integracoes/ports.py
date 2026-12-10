"""Ports (interfaces) da arquitetura hexagonal.

O resto do sistema depende SÓ destes contratos. Implementações ficam em adapters/.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Protocol

from apps.integracoes.domain.evento_esocial import EventoESocial


@dataclass(frozen=True, slots=True)
class ResultadoLote:
    processado: bool
    recibo: str = ""
    erro: str = ""


@dataclass(frozen=True, slots=True)
class PassoCopiloto:
    ordem: int
    instrucao: str
    campo: str = ""
    valor: str = ""


class ESocialGateway(Protocol):
    def enviar(self, evento: EventoESocial) -> str:
        """Envia o evento e devolve o protocolo do lote."""

    def consultar(self, protocolo: str) -> ResultadoLote: ...


class CopilotoESocial(Protocol):
    def roteiro(self, evento: EventoESocial) -> list[PassoCopiloto]:
        """Passo a passo para o empregador doméstico lançar no portal/app gov.br."""


class FgtsDigitalGateway(Protocol):
    def gerar_guia(self, empregador_id: int, competencia: date) -> str: ...


class PagamentoPix(Protocol):
    def cobrar(self, valor: Decimal, descricao: str) -> str:
        """Devolve o 'copia e cola' do Pix."""


class Mensageria(Protocol):
    def enviar(self, celular: str, texto: str) -> None: ...
