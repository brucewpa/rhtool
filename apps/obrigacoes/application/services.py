from __future__ import annotations

from datetime import date

from apps.empregadores.application.services import perfil_do_tenant_atual
from apps.obrigacoes.domain.calendario import GUIAS_POR_TIPO, vencimento
from apps.obrigacoes.infrastructure.models import Obrigacao


def gerar_obrigacoes_do_mes(competencia: date) -> list[Obrigacao]:
    perfil = perfil_do_tenant_atual()
    competencia = competencia.replace(day=1)
    criadas = []
    for guia in GUIAS_POR_TIPO[perfil.tipo]:
        obj, _ = Obrigacao.objects.get_or_create(
            tipo=guia.value,
            competencia=competencia,
            defaults={"vencimento": vencimento(guia, competencia), "empregador_id": perfil.id},
        )
        criadas.append(obj)
    return criadas


def listar_do_mes(ano: int, mes: int) -> list[Obrigacao]:
    return list(Obrigacao.objects.filter(vencimento__year=ano, vencimento__month=mes).order_by("vencimento"))
