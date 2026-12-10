from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, time, timedelta

DIAS = ["seg", "ter", "qua", "qui", "sex", "sab", "dom"]


@dataclass(frozen=True, slots=True)
class Turno:
    dia_semana: int  # 0 = segunda ... 6 = domingo
    inicio: time
    fim: time
    intervalo_minutos: int = 60

    def duracao_horas(self) -> float:
        ini = datetime.combine(datetime.min, self.inicio)
        fim = datetime.combine(datetime.min, self.fim)
        if fim <= ini:  # vira a noite
            fim += timedelta(days=1)
        return (fim - ini).total_seconds() / 3600 - self.intervalo_minutos / 60

    def fim_absoluto(self) -> datetime:
        base = datetime(2000, 1, 3)  # uma segunda-feira qualquer
        ini = base + timedelta(days=self.dia_semana, hours=self.inicio.hour, minutes=self.inicio.minute)
        return ini + timedelta(hours=self.duracao_horas(), minutes=self.intervalo_minutos)

    def inicio_absoluto(self) -> datetime:
        base = datetime(2000, 1, 3)
        return base + timedelta(days=self.dia_semana, hours=self.inicio.hour, minutes=self.inicio.minute)


@dataclass(slots=True)
class SemanaDeTrabalho:
    turnos: list[Turno] = field(default_factory=list)

    def horas_totais(self) -> float:
        return sum(t.duracao_horas() for t in self.turnos)

    def dias_de_folga(self) -> int:
        return 7 - len({t.dia_semana for t in self.turnos})
