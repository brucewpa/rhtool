from datetime import date
from decimal import Decimal

from ninja import Schema


class ObrigacaoOut(Schema):
    id: int
    tipo: str
    competencia: date
    vencimento: date
    valor_calculado: Decimal | None
    status: str
