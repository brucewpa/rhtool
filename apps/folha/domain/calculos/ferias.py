"""Férias: remuneração + 1/3 constitucional."""

from decimal import Decimal

from shared.domain.money import Dinheiro


def valor_ferias(salario: Dinheiro, dias: int = 30) -> Dinheiro:
    proporcional = Dinheiro(salario.valor * Decimal(dias) / Decimal(30))
    terco = Dinheiro(proporcional.valor / Decimal(3))
    return proporcional + terco
