"""Limites de jornada por vigência (Strategy + RegistroDeRegras).

Fim da escala 6x1 (PEC promulgada em 16/10/2026): 42 h e duas folgas desde 16/12/2026,
40 h cerca de 14 meses depois. Quando a data dos 40 h for oficial, registre Jornada40h aqui.
"""

from dataclasses import dataclass
from datetime import date

from shared.domain.vigencia import RegistroDeRegras


@dataclass(frozen=True, slots=True)
class RegraJornada:
    nome: str
    limite_semanal_horas: float
    limite_diario_horas: float
    folgas_minimas_semana: int
    descanso_entre_jornadas_horas: float = 11


JORNADA_44H = RegraJornada("44 h (CF/88)", 44, 8, 1)
JORNADA_42H = RegraJornada("42 h (fim da 6x1)", 42, 8, 2)
JORNADA_40H = RegraJornada("40 h (transição final)", 40, 8, 2)

REGRAS_JORNADA = RegistroDeRegras[RegraJornada]("jornada")
REGRAS_JORNADA.registrar(date(1988, 10, 5), None, JORNADA_44H)
REGRAS_JORNADA.registrar(date(2026, 12, 16), None, JORNADA_42H)
# TODO: REGRAS_JORNADA.registrar(date(2028, ?, ?), None, JORNADA_40H)  quando a data for publicada
