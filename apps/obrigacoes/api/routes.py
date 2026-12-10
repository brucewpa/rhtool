from ninja import Router

from apps.obrigacoes.api.schemas import ObrigacaoOut
from apps.obrigacoes.application import services

router = Router()


@router.get("/{ano}/{mes}", response=list[ObrigacaoOut])
def do_mes(request, ano: int, mes: int):
    return services.listar_do_mes(ano, mes)
