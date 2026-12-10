"""Value objects de documentos brasileiros, com validação de dígito verificador."""

from __future__ import annotations

import re
from dataclasses import dataclass

from shared.domain.errors import DomainError


def _so_digitos(valor: str) -> str:
    return re.sub(r"\D", "", valor or "")


def _digito(numeros: str, pesos: list[int]) -> str:
    resto = sum(int(n) * p for n, p in zip(numeros, pesos, strict=True)) % 11
    return "0" if resto < 2 else str(11 - resto)


@dataclass(frozen=True, slots=True)
class CPF:
    numero: str

    def __post_init__(self) -> None:
        n = _so_digitos(self.numero)
        if len(n) != 11 or n == n[0] * 11:
            raise DomainError("CPF inválido", "cpf_invalido")
        d1 = _digito(n[:9], list(range(10, 1, -1)))
        d2 = _digito(n[:9] + d1, list(range(11, 1, -1)))
        if n[-2:] != d1 + d2:
            raise DomainError("CPF inválido", "cpf_invalido")
        object.__setattr__(self, "numero", n)

    def formatado(self) -> str:
        n = self.numero
        return f"{n[:3]}.{n[3:6]}.{n[6:9]}-{n[9:]}"


@dataclass(frozen=True, slots=True)
class CNPJ:
    numero: str

    def __post_init__(self) -> None:
        n = _so_digitos(self.numero)
        if len(n) != 14 or n == n[0] * 14:
            raise DomainError("CNPJ inválido", "cnpj_invalido")
        pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        d1 = _digito(n[:12], pesos1)
        d2 = _digito(n[:12] + d1, [6, *pesos1])
        if n[-2:] != d1 + d2:
            raise DomainError("CNPJ inválido", "cnpj_invalido")
        object.__setattr__(self, "numero", n)
