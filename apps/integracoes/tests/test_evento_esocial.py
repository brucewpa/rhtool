import pytest

from apps.integracoes.domain.evento_esocial import EventoESocial, StatusEvento, TipoEvento
from shared.domain.errors import TransicaoInvalida


def test_fluxo_feliz():
    e = EventoESocial(TipoEvento.S2200, 1, {})
    e.marcar_enviado("P1")
    e.transicionar(StatusEvento.PROCESSANDO)
    e.marcar_aceito("R1")
    assert e.status == StatusEvento.ACEITO
    assert len(e.historico) == 3


def test_nao_pula_etapas():
    e = EventoESocial(TipoEvento.S2200, 1, {})
    with pytest.raises(TransicaoInvalida):
        e.marcar_aceito("R1")
