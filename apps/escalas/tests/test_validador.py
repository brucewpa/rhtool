from datetime import date, time

from apps.escalas.domain.modelos_prontos import cinco_por_dois
from apps.escalas.domain.turnos import SemanaDeTrabalho, Turno
from apps.escalas.domain.validador import validar_semana

ANTES_6X1 = date(2026, 12, 15)
DEPOIS_6X1 = date(2026, 12, 16)


def seis_por_um() -> SemanaDeTrabalho:
    # 6 dias de 7h20 = 44 h, uma folga
    return SemanaDeTrabalho([Turno(d, time(8), time(16, 20), 60) for d in range(6)])


def codigos(semana, dia):
    return {v.codigo for v in validar_semana(semana, dia)}


def test_6x1_era_valida_antes_de_16_12_2026():
    assert codigos(seis_por_um(), ANTES_6X1) == set()


def test_6x1_viola_42h_e_duas_folgas_depois():
    assert codigos(seis_por_um(), DEPOIS_6X1) == {"limite_semanal", "folgas"}


def test_modelo_5x2_e_valido():
    assert codigos(cinco_por_dois(), DEPOIS_6X1) == set()


def test_descanso_minimo_de_11h():
    semana = SemanaDeTrabalho([Turno(0, time(14), time(23), 60), Turno(1, time(6), time(12), 0)])
    assert "interjornada" in codigos(semana, DEPOIS_6X1)
