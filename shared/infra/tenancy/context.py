"""Guarda o tenant (empregador) da requisição ou da task atual.

Usa contextvars, então funciona com threads, async e Celery.

- `usando_tenant(42)`   → ORM e RLS enxergam só o empregador 42.
- `com_acesso_total()`  → RLS libera todas as linhas (admin da operação e workers que varrem
                          todos os clientes). Use com parcimônia.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar

ACESSO_TOTAL = "*"

_tenant_atual: ContextVar[int | None] = ContextVar("tenant_atual", default=None)
_valor_rls: ContextVar[str] = ContextVar("valor_rls", default="")


def tenant_atual() -> int | None:
    return _tenant_atual.get()


@contextmanager
def _valor_na_conexao(valor: str) -> Iterator[None]:
    from shared.infra.tenancy.rls import aplicar_na_conexao

    token = _valor_rls.set(valor)
    aplicar_na_conexao(valor)
    try:
        yield
    finally:
        _valor_rls.reset(token)
        aplicar_na_conexao(_valor_rls.get())


@contextmanager
def usando_tenant(empregador_id: int | None) -> Iterator[None]:
    """Use em tasks Celery e scripts:  with usando_tenant(42): ..."""
    token = _tenant_atual.set(empregador_id)
    try:
        with _valor_na_conexao(str(empregador_id) if empregador_id is not None else ""):
            yield
    finally:
        _tenant_atual.reset(token)


@contextmanager
def com_acesso_total() -> Iterator[None]:
    with _valor_na_conexao(ACESSO_TOTAL):
        yield
