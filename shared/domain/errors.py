"""Erros de domínio. A API converte DomainError em HTTP 422 (ver config/api.py)."""


class DomainError(Exception):
    codigo = "regra_violada"

    def __init__(self, mensagem: str, codigo: str | None = None) -> None:
        super().__init__(mensagem)
        if codigo:
            self.codigo = codigo


class RegraNaoEncontrada(DomainError):
    codigo = "regra_nao_encontrada"


class TransicaoInvalida(DomainError):
    codigo = "transicao_invalida"
