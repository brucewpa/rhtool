"""Escolhe qual adapter usar. Único lugar que conhece as implementações concretas.

Em testes, substitua com:  container.substituir(esocial=ESocialFake())
"""

from __future__ import annotations

from functools import cache

from django.conf import settings

from apps.integracoes.adapters import fakes
from apps.integracoes.adapters.esocial.copiloto import CopilotoDomestico
from apps.integracoes.ports import CopilotoESocial, ESocialGateway, Mensageria

_substitutos: dict[str, object] = {}


def substituir(**adapters: object) -> None:
    _substitutos.update(adapters)


def limpar_substitutos() -> None:
    _substitutos.clear()


def _real() -> bool:
    return settings.INTEGRACOES_MODO == "real"


def esocial() -> ESocialGateway:
    if "esocial" in _substitutos:
        return _substitutos["esocial"]  # type: ignore[return-value]
    return _esocial_padrao()


@cache
def _esocial_padrao() -> ESocialGateway:
    if _real():
        from apps.integracoes.adapters.esocial.webservice import ESocialWebservice

        return ESocialWebservice(settings.ESOCIAL_AMBIENTE)
    return fakes.ESocialFake()


def copiloto() -> CopilotoESocial:
    return _substitutos.get("copiloto") or CopilotoDomestico()  # type: ignore[return-value]


def mensageria() -> Mensageria:
    if "mensageria" in _substitutos:
        return _substitutos["mensageria"]  # type: ignore[return-value]
    return _mensageria_padrao()


@cache
def _mensageria_padrao() -> Mensageria:
    # TODO: if _real(): return WhatsAppCloud(...)
    return fakes.MensageriaFake()
