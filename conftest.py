"""Fixtures compartilhadas por todos os testes."""

import pytest

from apps.integracoes import container
from apps.integracoes.adapters.fakes import ESocialFake, MensageriaFake
from shared.domain.empregador import TipoEmpregador
from shared.infra.tenancy.context import usando_tenant


@pytest.fixture
def fakes():
    """Troca os adapters de integração por fakes inspecionáveis."""
    f = {"esocial": ESocialFake(), "mensageria": MensageriaFake()}
    container.substituir(**f)
    yield f
    container.limpar_substitutos()


@pytest.fixture
def criar_empregador(db):
    from apps.empregadores.models import Empregador

    def _criar(tipo: TipoEmpregador = TipoEmpregador.MEI, documento: str = "11222333000181"):
        return Empregador.objects.create(nome=f"Teste {tipo}", tipo=tipo.value, documento=documento)

    return _criar


@pytest.fixture
def tenant_mei(criar_empregador):
    emp = criar_empregador(TipoEmpregador.MEI)
    with usando_tenant(emp.id):
        yield emp


@pytest.fixture
def tenant_domestico(criar_empregador):
    emp = criar_empregador(TipoEmpregador.DOMESTICO, documento="52998224725")
    with usando_tenant(emp.id):
        yield emp
