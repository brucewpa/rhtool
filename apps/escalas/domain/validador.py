"""Valida uma semana de trabalho contra a regra vigente na data."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from apps.escalas.domain.regras_jornada import REGRAS_JORNADA, RegraJornada
from apps.escalas.domain.turnos import DIAS, SemanaDeTrabalho


@dataclass(frozen=True, slots=True)
class Violacao:
    codigo: str
    mensagem: str


def validar_semana(semana: SemanaDeTrabalho, referencia: date) -> list[Violacao]:
    regra = REGRAS_JORNADA.vigente_em(referencia)
    return [
        *_limite_semanal(semana, regra),
        *_limite_diario(semana, regra),
        *_folgas(semana, regra),
        *_descanso_entre_jornadas(semana, regra),
    ]


def _limite_semanal(semana: SemanaDeTrabalho, regra: RegraJornada) -> list[Violacao]:
    total = semana.horas_totais()
    if total > regra.limite_semanal_horas:
        return [
            Violacao(
                "limite_semanal",
                f"{total:g} h na semana; limite é {regra.limite_semanal_horas:g} h ({regra.nome})",
            )
        ]
    return []


def _limite_diario(semana: SemanaDeTrabalho, regra: RegraJornada) -> list[Violacao]:
    # TODO: acordo de compensação (até +2 h/dia, art. 59 CLT) e 12x36 como exceções
    return [
        Violacao(
            "limite_diario",
            f"{DIAS[t.dia_semana]}: {t.duracao_horas():g} h; limite é {regra.limite_diario_horas:g} h",
        )
        for t in semana.turnos
        if t.duracao_horas() > regra.limite_diario_horas
    ]


def _folgas(semana: SemanaDeTrabalho, regra: RegraJornada) -> list[Violacao]:
    if semana.dias_de_folga() < regra.folgas_minimas_semana:
        return [
            Violacao(
                "folgas",
                f"{semana.dias_de_folga()} folga(s); mínimo é {regra.folgas_minimas_semana}",
            )
        ]
    return []


def _descanso_entre_jornadas(semana: SemanaDeTrabalho, regra: RegraJornada) -> list[Violacao]:
    violacoes = []
    ordenados = sorted(semana.turnos, key=lambda t: t.inicio_absoluto())
    for anterior, proximo in zip(ordenados, ordenados[1:], strict=False):
        descanso = (proximo.inicio_absoluto() - anterior.fim_absoluto()).total_seconds() / 3600
        if descanso < regra.descanso_entre_jornadas_horas:
            violacoes.append(
                Violacao(
                    "interjornada",
                    f"{DIAS[proximo.dia_semana]}: só {descanso:g} h de descanso (mínimo 11 h)",
                )
            )
    return violacoes
