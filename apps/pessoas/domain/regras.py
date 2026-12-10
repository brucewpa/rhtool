"""Regras de admissão. Cada regra é uma função pequena e testável."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

from apps.pessoas.domain.entidades import Empregado
from shared.domain.errors import DomainError
from shared.domain.tabelas_legais import SALARIO_MINIMO


def validar_piso_salarial(empregado: Empregado) -> None:
    # TODO: considerar piso estadual e piso de convenção coletiva
    minimo: Decimal = SALARIO_MINIMO.vigente_em(empregado.data_inicio)
    proporcional = minimo * Decimal(empregado.jornada_semanal_horas) / Decimal(44)
    if empregado.salario < proporcional.quantize(Decimal("0.01")):
        raise DomainError(f"Salário abaixo do mínimo proporcional (R$ {proporcional:.2f})", "abaixo_do_piso")


def validar_limite_do_empregador(limite: int | None, ativos: int) -> None:
    if limite is not None and ativos >= limite:
        raise DomainError(
            "MEI pode ter só 1 empregado. Contratar outro causa desenquadramento do MEI.",
            "limite_mei",
        )


def validar_prazo_admissao(data_inicio: date, hoje: date) -> None:
    # O evento de admissão vai ao eSocial até o dia anterior ao início do trabalho.
    if data_inicio <= hoje:
        raise DomainError("A admissão precisa ser informada antes do primeiro dia de trabalho", "prazo")
