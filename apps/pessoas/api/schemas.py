from datetime import date
from decimal import Decimal

from ninja import Schema


class AdmissaoIn(Schema):
    nome: str
    cpf: str
    cargo: str
    salario: Decimal
    jornada_semanal_horas: int = 42
    data_inicio: date
    celular: str = ""


class EmpregadoOut(Schema):
    id: int
    nome: str
    cpf: str
    cargo: str
    salario: Decimal
    situacao: str
