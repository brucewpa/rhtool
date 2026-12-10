"""Dinheiro sempre em Decimal, arredondado em centavos (nunca float)."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

CENTAVO = Decimal("0.01")


@dataclass(frozen=True, slots=True)
class Dinheiro:
    valor: Decimal

    def __post_init__(self) -> None:
        object.__setattr__(self, "valor", Decimal(self.valor).quantize(CENTAVO, ROUND_HALF_UP))

    @classmethod
    def de(cls, valor: str | int | Decimal) -> Dinheiro:
        return cls(Decimal(str(valor)))

    def __add__(self, outro: Dinheiro) -> Dinheiro:
        return Dinheiro(self.valor + outro.valor)

    def __sub__(self, outro: Dinheiro) -> Dinheiro:
        return Dinheiro(self.valor - outro.valor)

    def __mul__(self, fator: Decimal | int) -> Dinheiro:
        return Dinheiro(self.valor * Decimal(fator))

    def percentual(self, aliquota: Decimal) -> Dinheiro:
        """Ex.: Dinheiro.de(1000).percentual(Decimal('8')) -> 80,00"""
        return Dinheiro(self.valor * aliquota / Decimal(100))

    def __str__(self) -> str:
        return f"R$ {self.valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


ZERO = Dinheiro(Decimal(0))
