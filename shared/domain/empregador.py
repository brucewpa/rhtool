"""Conceito compartilhado por todos os contextos: o tipo de empregador."""

from enum import StrEnum


class TipoEmpregador(StrEnum):
    DOMESTICO = "domestico"  # pessoa física (CPF), eSocial Doméstico
    MEI = "mei"
    EMPRESA = "empresa"  # ME/EPP no Simples (salões etc.)
