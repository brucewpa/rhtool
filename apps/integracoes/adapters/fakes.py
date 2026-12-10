"""Adapters falsos para desenvolvimento local e testes. Não falam com ninguém."""

from __future__ import annotations

import uuid
from datetime import date
from decimal import Decimal

from apps.integracoes.domain.evento_esocial import EventoESocial
from apps.integracoes.ports import ResultadoLote


class ESocialFake:
    def __init__(self) -> None:
        self.enviados: list[EventoESocial] = []

    def enviar(self, evento: EventoESocial) -> str:
        self.enviados.append(evento)
        return f"PROT-{uuid.uuid4().hex[:10]}"

    def consultar(self, protocolo: str) -> ResultadoLote:
        return ResultadoLote(processado=True, recibo=f"REC-{protocolo[5:]}")


class FgtsDigitalFake:
    def gerar_guia(self, empregador_id: int, competencia: date) -> str:
        return f"GFD-{empregador_id}-{competencia:%Y%m}"


class PixFake:
    def cobrar(self, valor: Decimal, descricao: str) -> str:
        return f"00020126-FAKE-{valor}"


class MensageriaFake:
    def __init__(self) -> None:
        self.mensagens: list[tuple[str, str]] = []

    def enviar(self, celular: str, texto: str) -> None:
        self.mensagens.append((celular, texto))
        print(f"[mensageria-fake] {celular}: {texto}")
