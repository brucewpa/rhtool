from datetime import date, time

from ninja import Schema


class TurnoIn(Schema):
    dia_semana: int
    inicio: time
    fim: time
    intervalo_minutos: int = 60


class SemanaIn(Schema):
    referencia: date
    turnos: list[TurnoIn]


class ViolacaoOut(Schema):
    codigo: str
    mensagem: str


class ValidacaoOut(Schema):
    valida: bool
    horas_semana: float
    violacoes: list[ViolacaoOut]
