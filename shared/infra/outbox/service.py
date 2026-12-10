"""API do outbox para os apps de negócio.

Publicar (dentro da transação do caso de uso):
    publicar("pessoas.empregado_admitido", {"empregado_id": 1}, chave="admissao:1")

Consumir (no apps.py do app interessado, em ready()):
    @ao_receber("pessoas.empregado_admitido")
    def enviar_admissao(payload: dict) -> None: ...
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from shared.infra.outbox.models import MensagemOutbox
from shared.infra.tenancy.context import tenant_atual

Handler = Callable[[dict[str, Any]], None]
_handlers: dict[str, list[Handler]] = {}


def publicar(tipo: str, payload: dict[str, Any], *, chave: str) -> MensagemOutbox:
    msg, _ = MensagemOutbox.objects.get_or_create(
        chave_idempotencia=chave,
        defaults={"tipo": tipo, "payload": payload, "empregador_id": tenant_atual() or 0},
    )
    return msg


def ao_receber(tipo: str) -> Callable[[Handler], Handler]:
    def decorador(func: Handler) -> Handler:
        _handlers.setdefault(tipo, []).append(func)
        return func

    return decorador


def handlers_de(tipo: str) -> list[Handler]:
    return list(_handlers.get(tipo, []))
