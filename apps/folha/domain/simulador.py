"""Simulador: "quanto custa registrar alguém com salário X?" (onboarding)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from apps.folha.domain.calculos.decimo_terceiro import valor_decimo_terceiro
from apps.folha.domain.calculos.ferias import valor_ferias
from apps.folha.domain.encargos import tabela_de_encargos
from shared.domain.empregador import TipoEmpregador
from shared.domain.money import Dinheiro


@dataclass(frozen=True, slots=True)
class CustoEmpregado:
    salario: Dinheiro
    encargos_mensais: dict[str, Dinheiro]
    provisao_ferias_mensal: Dinheiro
    provisao_13_mensal: Dinheiro
    custo_mensal: Dinheiro
    custo_anual: Dinheiro


def simular_custo(tipo: TipoEmpregador, salario: Dinheiro, competencia: date) -> CustoEmpregado:
    tabela = tabela_de_encargos(tipo, competencia)
    encargos = tabela.calcular(salario)
    ferias_mes = Dinheiro(valor_ferias(salario).valor / Decimal(12))
    decimo_mes = Dinheiro(valor_decimo_terceiro(salario).valor / Decimal(12))
    # Encargos também incidem sobre férias e 13º
    encargos_provisoes = tabela.total(ferias_mes + decimo_mes)

    mensal = salario + tabela.total(salario) + ferias_mes + decimo_mes + encargos_provisoes
    return CustoEmpregado(
        salario=salario,
        encargos_mensais=encargos,
        provisao_ferias_mensal=ferias_mes,
        provisao_13_mensal=decimo_mes,
        custo_mensal=mensal,
        custo_anual=mensal * 12,
    )
