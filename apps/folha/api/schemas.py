from datetime import date
from decimal import Decimal

from ninja import Schema


class SimulacaoIn(Schema):
    tipo_empregador: str  # domestico | mei | empresa
    salario: Decimal
    competencia: date


class SimulacaoOut(Schema):
    salario: Decimal
    encargos_mensais: dict[str, Decimal]
    provisao_ferias_mensal: Decimal
    provisao_13_mensal: Decimal
    custo_mensal: Decimal
    custo_anual: Decimal
