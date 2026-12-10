from ninja import Router

from apps.escalas.api.schemas import SemanaIn, ValidacaoOut, ViolacaoOut
from apps.escalas.application import services
from apps.escalas.domain.turnos import SemanaDeTrabalho, Turno

router = Router()


@router.post("/validar", response=ValidacaoOut)
def validar(request, body: SemanaIn):
    """Validação em tempo real usada pelo editor visual de escalas."""
    semana = SemanaDeTrabalho([Turno(**t.dict()) for t in body.turnos])
    violacoes = services.validar(semana, body.referencia)
    return ValidacaoOut(
        valida=not violacoes,
        horas_semana=semana.horas_totais(),
        violacoes=[ViolacaoOut(codigo=v.codigo, mensagem=v.mensagem) for v in violacoes],
    )
