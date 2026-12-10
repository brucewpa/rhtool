"""Rotas finas: convertem HTTP <-> caso de uso. Nenhuma regra de negócio aqui."""

from ninja import Router

from apps.pessoas.api.schemas import AdmissaoIn, EmpregadoOut
from apps.pessoas.application.admitir_empregado import AdmitirEmpregado, DadosAdmissao
from apps.pessoas.domain.entidades import Empregado
from apps.pessoas.infrastructure.repositories import EmpregadoRepository

router = Router()


def _saida(e: Empregado) -> EmpregadoOut:
    return EmpregadoOut(
        id=e.id or 0,
        nome=e.nome,
        cpf=e.cpf.formatado(),
        cargo=e.cargo,
        salario=e.salario,
        situacao=e.situacao.value,
    )


@router.get("/empregados", response=list[EmpregadoOut])
def listar(request):
    return [_saida(e) for e in EmpregadoRepository().listar()]


@router.post("/empregados", response={201: EmpregadoOut})
def admitir(request, body: AdmissaoIn):
    empregado = AdmitirEmpregado().executar(DadosAdmissao(**body.dict()))
    return 201, _saida(empregado)
