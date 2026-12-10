"""Tabelas legais usadas por vários contextos, versionadas por vigência.

Ao mudar a lei: acrescente uma linha `registrar(...)` com a nova data. Não apague as antigas,
porque folhas passadas precisam ser recalculadas com a regra da época.
"""

from datetime import date
from decimal import Decimal

from shared.domain.vigencia import RegistroDeRegras

SALARIO_MINIMO = RegistroDeRegras[Decimal]("salario_minimo")
SALARIO_MINIMO.registrar(date(2025, 1, 1), None, Decimal("1518.00"))
SALARIO_MINIMO.registrar(date(2026, 1, 1), None, Decimal("1621.00"))
