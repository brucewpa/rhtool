"""Porta pública do contexto empregadores."""

from apps.empregadores.domain.tipos import PerfilEmpregador
from apps.empregadores.infrastructure import repositories
from shared.domain.errors import DomainError
from shared.infra.tenancy.context import tenant_atual


def perfil_do_tenant_atual() -> PerfilEmpregador:
    tid = tenant_atual()
    if tid is None:
        raise DomainError("Nenhum empregador selecionado", "sem_tenant")
    return repositories.obter_perfil(tid)
