from apps.empregadores.domain.tipos import PerfilEmpregador, TipoEmpregador
from apps.empregadores.infrastructure.models import Empregador, Membro


def usuario_e_membro(usuario_id: int, empregador_id: int) -> bool:
    return Membro.objects.filter(usuario_id=usuario_id, empregador_id=empregador_id).exists()


def obter_perfil(empregador_id: int) -> PerfilEmpregador:
    e = Empregador.objects.only("id", "nome", "tipo").get(pk=empregador_id)
    return PerfilEmpregador(id=e.id, nome=e.nome, tipo=TipoEmpregador(e.tipo))
