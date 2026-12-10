from ninja import Router

from apps.folha.api.schemas import SimulacaoIn, SimulacaoOut
from apps.folha.application import simular_custo

router = Router()


@router.post("/simular-custo", response=SimulacaoOut, auth=None)
def simular(request, body: SimulacaoIn):
    """Público (sem login): usado na página de entrada do produto."""
    c = simular_custo.executar(body.tipo_empregador, body.salario, body.competencia)
    return SimulacaoOut(
        salario=c.salario.valor,
        encargos_mensais={k: v.valor for k, v in c.encargos_mensais.items()},
        provisao_ferias_mensal=c.provisao_ferias_mensal.valor,
        provisao_13_mensal=c.provisao_13_mensal.valor,
        custo_mensal=c.custo_mensal.valor,
        custo_anual=c.custo_anual.valor,
    )
