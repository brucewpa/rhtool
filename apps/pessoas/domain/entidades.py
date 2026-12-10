"""Entidades do contexto pessoas (Python puro)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from enum import StrEnum

from shared.domain.documentos import CPF


class SituacaoEmpregado(StrEnum):
    PRE_ADMISSAO = "pre_admissao"  # aguardando documentos/assinatura
    ATIVO = "ativo"
    AFASTADO = "afastado"
    DESLIGADO = "desligado"


@dataclass(slots=True)
class Empregado:
    nome: str
    cpf: CPF
    cargo: str
    salario: Decimal
    jornada_semanal_horas: int
    data_inicio: date
    celular: str = ""
    situacao: SituacaoEmpregado = SituacaoEmpregado.PRE_ADMISSAO
    id: int | None = field(default=None)

    def ativar(self) -> None:
        self.situacao = SituacaoEmpregado.ATIVO

    def desligar(self) -> None:
        self.situacao = SituacaoEmpregado.DESLIGADO
