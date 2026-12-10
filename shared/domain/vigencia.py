"""Regras com vigência + Strategy.

Toda regra trabalhista tem data de início e (opcionalmente) fim. O cálculo pergunta ao
registro "qual implementação vale nesta data?" e recebe a Strategy certa, sem `if ano == ...`
espalhado pelo código.

    jornada = RegistroDeRegras[RegraJornada]("jornada_semanal")
    jornada.registrar(date(1988, 10, 5), None, Jornada44h())
    jornada.registrar(date(2026, 12, 16), None, Jornada42h())   # fecha a anterior
    jornada.vigente_em(date(2027, 1, 10))  # -> Jornada42h
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Generic, TypeVar

from shared.domain.errors import RegraNaoEncontrada

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class Vigencia:
    inicio: date
    fim: date | None = None  # None = vigente até nova regra

    def contem(self, dia: date) -> bool:
        return self.inicio <= dia and (self.fim is None or dia <= self.fim)


@dataclass(frozen=True, slots=True)
class _Entrada(Generic[T]):
    vigencia: Vigencia
    regra: T


class RegistroDeRegras(Generic[T]):
    def __init__(self, nome: str) -> None:
        self.nome = nome
        self._entradas: list[_Entrada[T]] = []

    def registrar(self, inicio: date, fim: date | None, regra: T) -> None:
        # Se a regra anterior estava em aberto, fecha no dia anterior ao novo início.
        if self._entradas and self._entradas[-1].vigencia.fim is None:
            anterior = self._entradas[-1]
            fim_anterior = date.fromordinal(inicio.toordinal() - 1)
            self._entradas[-1] = _Entrada(Vigencia(anterior.vigencia.inicio, fim_anterior), anterior.regra)
        self._entradas.append(_Entrada(Vigencia(inicio, fim), regra))

    def vigente_em(self, dia: date) -> T:
        for entrada in reversed(self._entradas):
            if entrada.vigencia.contem(dia):
                return entrada.regra
        raise RegraNaoEncontrada(f"Nenhuma regra '{self.nome}' vigente em {dia:%d/%m/%Y}")
