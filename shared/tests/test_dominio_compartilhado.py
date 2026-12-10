from datetime import date
from decimal import Decimal

import pytest

from shared.domain.documentos import CPF
from shared.domain.errors import DomainError, RegraNaoEncontrada
from shared.domain.money import Dinheiro
from shared.domain.vigencia import RegistroDeRegras


def test_dinheiro_arredonda_em_centavos():
    assert Dinheiro.de("1621").percentual(Decimal("8")).valor == Decimal("129.68")
    assert str(Dinheiro.de("1621.5")) == "R$ 1.621,50"


def test_cpf_valida_digito():
    assert CPF("529.982.247-25").formatado() == "529.982.247-25"
    with pytest.raises(DomainError):
        CPF("111.111.111-11")


def test_registro_escolhe_regra_pela_data():
    reg = RegistroDeRegras[str]("teste")
    reg.registrar(date(2020, 1, 1), None, "antiga")
    reg.registrar(date(2026, 12, 16), None, "nova")
    assert reg.vigente_em(date(2026, 12, 15)) == "antiga"
    assert reg.vigente_em(date(2026, 12, 16)) == "nova"
    with pytest.raises(RegraNaoEncontrada):
        reg.vigente_em(date(2019, 1, 1))
