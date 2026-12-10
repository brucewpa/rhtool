"""Reage a eventos de outros contextos (via outbox). Registrado em apps.py::ready()."""

from apps.integracoes.application.enviar_evento import registrar_e_enviar
from apps.integracoes.domain.evento_esocial import TipoEvento
from shared.domain.empregador import TipoEmpregador
from shared.infra.outbox.service import ao_receber


@ao_receber("pessoas.empregado_admitido")
def enviar_admissao(payload: dict) -> None:
    registrar_e_enviar(
        TipoEvento.S2200,
        payload["empregado_id"],
        payload,
        via_webservice=payload["tipo_empregador"] != TipoEmpregador.DOMESTICO,
    )
