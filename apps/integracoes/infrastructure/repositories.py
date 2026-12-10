from apps.integracoes.domain.evento_esocial import EventoESocial, StatusEvento, TipoEvento
from apps.integracoes.infrastructure.models import EventoESocialModel

_CAMPOS = ("payload", "status", "protocolo", "recibo", "motivo_rejeicao", "historico")


class EventoESocialRepository:
    def salvar(self, e: EventoESocial) -> EventoESocial:
        dados = {c: getattr(e, c) for c in _CAMPOS}
        dados["status"] = e.status.value
        obj, _ = EventoESocialModel.objects.update_or_create(
            pk=e.id, defaults={"tipo": e.tipo.value, "referencia_id": e.referencia_id, **dados}
        )
        e.id = obj.pk
        return e

    def em_processamento(self) -> list[tuple[int, EventoESocial]]:
        """Todos os clientes (uso do worker). Devolve (empregador_id, evento)."""
        qs = EventoESocialModel.todos.filter(status__in=[StatusEvento.ENVIADO, StatusEvento.PROCESSANDO])
        return [(o.empregador_id, self._para_dominio(o)) for o in qs]

    @staticmethod
    def _para_dominio(o: EventoESocialModel) -> EventoESocial:
        return EventoESocial(
            id=o.pk,
            tipo=TipoEvento(o.tipo),
            referencia_id=o.referencia_id,
            payload=o.payload,
            status=StatusEvento(o.status),
            protocolo=o.protocolo,
            recibo=o.recibo,
            motivo_rejeicao=o.motivo_rejeicao,
            historico=list(o.historico),
        )
