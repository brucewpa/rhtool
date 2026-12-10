from dataclasses import dataclass

from shared.domain.empregador import TipoEmpregador

__all__ = ["PerfilEmpregador", "TipoEmpregador"]


@dataclass(frozen=True, slots=True)
class PerfilEmpregador:
    """Visão de leitura que os outros contextos recebem (não é o model)."""

    id: int
    nome: str
    tipo: TipoEmpregador

    @property
    def envia_por_webservice(self) -> bool:
        # Não existe webservice do eSocial para empregador doméstico: usa o modo copiloto.
        return self.tipo != TipoEmpregador.DOMESTICO

    @property
    def limite_de_empregados(self) -> int | None:
        return 1 if self.tipo == TipoEmpregador.MEI else None
