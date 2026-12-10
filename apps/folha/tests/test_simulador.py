from datetime import date
from decimal import Decimal

from apps.folha.domain.calculos.ferias import valor_ferias
from apps.folha.domain.simulador import simular_custo
from shared.domain.empregador import TipoEmpregador
from shared.domain.money import Dinheiro


def test_ferias_tem_um_terco():
    assert valor_ferias(Dinheiro.de("3000")).valor == Decimal("4000.00")


def test_simulador_domestico_tem_encargos_da_lc150():
    custo = simular_custo(TipoEmpregador.DOMESTICO, Dinheiro.de("1621"), date(2027, 1, 1))
    assert set(custo.encargos_mensais) == {
        "INSS patronal",
        "GILRAT",
        "FGTS",
        "Antecipação multa FGTS",
    }
    assert custo.custo_mensal.valor > Decimal("1621")
    assert custo.custo_anual == custo.custo_mensal * 12
