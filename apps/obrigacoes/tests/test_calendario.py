from datetime import date

from apps.obrigacoes.domain.calendario import TipoGuia, vencimento


def test_dae_domestico_vence_dia_7_do_mes_seguinte():
    # competência nov/2026 → 07/12/2026 (segunda-feira)
    assert vencimento(TipoGuia.DAE_DOMESTICO, date(2026, 11, 1)) == date(2026, 12, 7)


def test_antecipa_quando_cai_no_fim_de_semana():
    # 07/02/2027 é domingo → antecipa para sexta 05/02
    assert vencimento(TipoGuia.DAE_DOMESTICO, date(2027, 1, 1)) == date(2027, 2, 5)
