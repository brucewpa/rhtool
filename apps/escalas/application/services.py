"""UC02 Montar escala — casos de uso."""

from __future__ import annotations

from datetime import date

from django.db import transaction

from apps.escalas.domain.turnos import SemanaDeTrabalho
from apps.escalas.domain.validador import Violacao, validar_semana
from apps.escalas.infrastructure.models import EscalaModel, TurnoModel
from shared.domain.errors import DomainError
from shared.infra.outbox.service import publicar


def validar(semana: SemanaDeTrabalho, referencia: date) -> list[Violacao]:
    return validar_semana(semana, referencia)


def publicar_escala(empregado_id: int, nome: str, semana: SemanaDeTrabalho, valida_a_partir: date) -> int:
    violacoes = validar_semana(semana, valida_a_partir)
    if violacoes:
        raise DomainError("; ".join(v.mensagem for v in violacoes), "escala_invalida")

    with transaction.atomic():
        escala = EscalaModel.objects.create(
            empregado_id=empregado_id,
            nome=nome,
            valida_a_partir=valida_a_partir,
            status=EscalaModel.Status.PUBLICADA,
        )
        TurnoModel.objects.bulk_create(
            TurnoModel(
                escala=escala,
                empregador_id=escala.empregador_id,
                dia_semana=t.dia_semana,
                inicio=t.inicio,
                fim=t.fim,
                intervalo_minutos=t.intervalo_minutos,
            )
            for t in semana.turnos
        )
        # Notificação ao empregado (app/WhatsApp) sai pelo outbox
        publicar(
            "escalas.escala_publicada",
            {"escala_id": escala.pk, "empregado_id": empregado_id},
            chave=f"escala_publicada:{escala.pk}",
        )
    return escala.pk
