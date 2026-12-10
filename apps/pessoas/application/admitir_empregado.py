"""UC01 Admitir empregado — caso de uso.

Passos: valida regras → grava → publica evento no outbox (mesma transação).
O envio ao eSocial acontece depois, no worker (apps/integracoes/handlers.py).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from apps.empregadores.application.services import perfil_do_tenant_atual
from apps.pessoas.domain import regras
from apps.pessoas.domain.entidades import Empregado
from apps.pessoas.infrastructure.repositories import EmpregadoRepository
from shared.domain.documentos import CPF
from shared.infra.outbox.service import publicar

EVENTO_ADMITIDO = "pessoas.empregado_admitido"


@dataclass(frozen=True, slots=True)
class DadosAdmissao:
    nome: str
    cpf: str
    cargo: str
    salario: Decimal
    jornada_semanal_horas: int
    data_inicio: date
    celular: str = ""


class AdmitirEmpregado:
    def __init__(self, repo: EmpregadoRepository | None = None) -> None:
        self.repo = repo or EmpregadoRepository()

    def executar(self, dados: DadosAdmissao, hoje: date | None = None) -> Empregado:
        hoje = hoje or timezone.localdate()
        perfil = perfil_do_tenant_atual()
        empregado = Empregado(
            nome=dados.nome,
            cpf=CPF(dados.cpf),
            cargo=dados.cargo,
            salario=dados.salario,
            jornada_semanal_horas=dados.jornada_semanal_horas,
            data_inicio=dados.data_inicio,
            celular=dados.celular,
        )

        regras.validar_limite_do_empregador(perfil.limite_de_empregados, self.repo.contar_ativos())
        regras.validar_piso_salarial(empregado)
        regras.validar_prazo_admissao(empregado.data_inicio, hoje)

        with transaction.atomic():
            empregado = self.repo.salvar(empregado)
            publicar(
                EVENTO_ADMITIDO,
                {"empregado_id": empregado.id, "tipo_empregador": perfil.tipo.value},
                chave=f"admissao:{empregado.id}",
            )
        return empregado
