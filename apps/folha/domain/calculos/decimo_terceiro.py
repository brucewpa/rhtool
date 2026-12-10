"""13º salário proporcional aos meses (avos) trabalhados no ano."""

from decimal import Decimal

from shared.domain.money import Dinheiro


def valor_decimo_terceiro(salario: Dinheiro, avos: int = 12) -> Dinheiro:
    if not 0 <= avos <= 12:
        raise ValueError("avos deve estar entre 0 e 12")
    return Dinheiro(salario.valor * Decimal(avos) / Decimal(12))
