from datetime import date
from decimal import Decimal

from apps.folha.domain.simulador import CustoEmpregado, simular_custo
from shared.domain.empregador import TipoEmpregador
from shared.domain.money import Dinheiro


def executar(tipo: str, salario: Decimal, competencia: date) -> CustoEmpregado:
    return simular_custo(TipoEmpregador(tipo), Dinheiro(salario), competencia)
