"""Modelos de escala prontos (UC02). Cada um é uma função que devolve uma semana."""

from datetime import time

from apps.escalas.domain.turnos import SemanaDeTrabalho, Turno


def cinco_por_dois(inicio: time = time(8), fim: time = time(17)) -> SemanaDeTrabalho:
    """Seg a sex, 8 h por dia com 1 h de intervalo = 40 h, duas folgas."""
    return SemanaDeTrabalho([Turno(d, inicio, fim, 60) for d in range(5)])


def meio_periodo(inicio: time = time(8), fim: time = time(12)) -> SemanaDeTrabalho:
    return SemanaDeTrabalho([Turno(d, inicio, fim, 0) for d in range(5)])


MODELOS = {"5x2": cinco_por_dois, "meio_periodo": meio_periodo}
# TODO: 12x36 (alterna semanas), folguista, fim de semana
