"""Encargos do empregador: um Strategy por tipo, escolhido por tipo + data.

Para adicionar um tipo novo: crie a classe e registre em ENCARGOS.
Para mudar uma alíquota por lei: registre uma nova versão com a data de início.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from shared.domain.empregador import TipoEmpregador
from shared.domain.money import Dinheiro
from shared.domain.vigencia import RegistroDeRegras


@dataclass(frozen=True, slots=True)
class Encargo:
    nome: str
    aliquota: Decimal  # em %


@dataclass(frozen=True, slots=True)
class TabelaEncargos:
    encargos: tuple[Encargo, ...]

    def calcular(self, base: Dinheiro) -> dict[str, Dinheiro]:
        return {e.nome: base.percentual(e.aliquota) for e in self.encargos}

    def total(self, base: Dinheiro) -> Dinheiro:
        return sum(self.calcular(base).values(), Dinheiro.de(0))


# LC 150/2015 — valores do plano, CONFIRMAR no manual do eSocial Doméstico
DOMESTICO_2015 = TabelaEncargos(
    (
        Encargo("INSS patronal", Decimal("8")),
        Encargo("GILRAT", Decimal("0.8")),
        Encargo("FGTS", Decimal("8")),
        Encargo("Antecipação multa FGTS", Decimal("3.2")),
    )
)

# MEI com empregado — CONFIRMAR
MEI_2009 = TabelaEncargos(
    (
        Encargo("INSS patronal", Decimal("3")),
        Encargo("FGTS", Decimal("8")),
    )
)

# Simples Nacional, anexos I a III e V (CPP dentro do DAS). TODO: anexo IV paga CPP de 20%.
EMPRESA_SIMPLES = TabelaEncargos((Encargo("FGTS", Decimal("8")),))


def _registro(nome: str, inicio: date, tabela: TabelaEncargos) -> RegistroDeRegras[TabelaEncargos]:
    reg = RegistroDeRegras[TabelaEncargos](nome)
    reg.registrar(inicio, None, tabela)
    return reg


ENCARGOS: dict[TipoEmpregador, RegistroDeRegras[TabelaEncargos]] = {
    TipoEmpregador.DOMESTICO: _registro("encargos_domestico", date(2015, 10, 1), DOMESTICO_2015),
    TipoEmpregador.MEI: _registro("encargos_mei", date(2009, 7, 1), MEI_2009),
    TipoEmpregador.EMPRESA: _registro("encargos_empresa", date(2007, 7, 1), EMPRESA_SIMPLES),
}


def tabela_de_encargos(tipo: TipoEmpregador, competencia: date) -> TabelaEncargos:
    return ENCARGOS[tipo].vigente_em(competencia)
