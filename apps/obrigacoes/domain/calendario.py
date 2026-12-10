"""Vencimentos das guias. Valores do plano: CONFIRMAR com a legislação vigente."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from enum import StrEnum

from shared.domain.empregador import TipoEmpregador


class TipoGuia(StrEnum):
    DAE_DOMESTICO = "dae_domestico"
    DAE_MEI = "dae_mei"
    FGTS_DIGITAL = "fgts_digital"


@dataclass(frozen=True, slots=True)
class RegraVencimento:
    dia: int
    antecipa_se_nao_util: bool = True


REGRAS: dict[TipoGuia, RegraVencimento] = {
    TipoGuia.DAE_DOMESTICO: RegraVencimento(dia=7),
    TipoGuia.DAE_MEI: RegraVencimento(dia=20),
    TipoGuia.FGTS_DIGITAL: RegraVencimento(dia=20),
}

GUIAS_POR_TIPO: dict[TipoEmpregador, list[TipoGuia]] = {
    TipoEmpregador.DOMESTICO: [TipoGuia.DAE_DOMESTICO],
    TipoEmpregador.MEI: [TipoGuia.DAE_MEI, TipoGuia.FGTS_DIGITAL],
    TipoEmpregador.EMPRESA: [TipoGuia.FGTS_DIGITAL],
}


def eh_dia_util(dia: date, feriados: frozenset[date] = frozenset()) -> bool:
    return dia.weekday() < 5 and dia not in feriados


def vencimento(guia: TipoGuia, competencia: date, feriados: frozenset[date] = frozenset()) -> date:
    """Guia da competência (mês M) vence no mês M+1."""
    regra = REGRAS[guia]
    proximo_mes = (competencia.replace(day=1) + timedelta(days=32)).replace(day=1)
    dia = proximo_mes.replace(day=regra.dia)
    passo = -1 if regra.antecipa_se_nao_util else 1
    while not eh_dia_util(dia, feriados):
        dia += timedelta(days=passo)
    return dia
