"""Ponto único da API (Django Ninja). Cada contexto registra o seu router aqui.

A documentação OpenAPI fica em /api/docs e o schema em /api/openapi.json
(usado para gerar o cliente TypeScript do web e do app).
"""

from ninja import NinjaAPI

from apps.escalas.api.routes import router as escalas_router
from apps.folha.api.routes import router as folha_router
from apps.obrigacoes.api.routes import router as obrigacoes_router
from apps.pessoas.api.routes import router as pessoas_router
from shared.domain.errors import DomainError

api = NinjaAPI(title="HR-tool API", version="0.1.0")

api.add_router("/pessoas", pessoas_router, tags=["Pessoas"])
api.add_router("/escalas", escalas_router, tags=["Escalas"])
api.add_router("/folha", folha_router, tags=["Folha"])
api.add_router("/obrigacoes", obrigacoes_router, tags=["Obrigações"])


@api.exception_handler(DomainError)
def erro_de_dominio(request, exc: DomainError):
    """Toda regra de negócio violada vira 422 com mensagem legível."""
    return api.create_response(request, {"codigo": exc.codigo, "mensagem": str(exc)}, status=422)
