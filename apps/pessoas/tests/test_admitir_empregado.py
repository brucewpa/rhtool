from datetime import date
from decimal import Decimal

import pytest

from apps.integracoes.models import EventoESocialModel
from apps.pessoas.application.admitir_empregado import AdmitirEmpregado, DadosAdmissao
from shared.domain.errors import DomainError
from shared.infra.outbox.models import MensagemOutbox
from shared.infra.outbox.tasks import despachar_pendentes

HOJE = date(2027, 1, 4)


def dados(**kw):
    base = dict(
        nome="Ana",
        cpf="529.982.247-25",
        cargo="Auxiliar",
        salario=Decimal("1621.00"),
        jornada_semanal_horas=42,
        data_inicio=date(2027, 1, 5),
    )
    return DadosAdmissao(**{**base, **kw})


@pytest.mark.django_db
def test_admissao_mei_grava_e_publica_no_outbox(tenant_mei, fakes):
    empregado = AdmitirEmpregado().executar(dados(), hoje=HOJE)

    assert empregado.id
    assert MensagemOutbox.objects.filter(chave_idempotencia=f"admissao:{empregado.id}").exists()

    # Worker do outbox envia o S-2200 pelo webservice (fake)
    despachar_pendentes()
    assert len(fakes["esocial"].enviados) == 1
    assert EventoESocialModel.objects.get().status == "enviado"


@pytest.mark.django_db
def test_domestico_vai_para_copiloto(tenant_domestico, fakes):
    AdmitirEmpregado().executar(dados(), hoje=HOJE)
    despachar_pendentes()
    assert fakes["esocial"].enviados == []
    assert EventoESocialModel.objects.get().status == "aguardando_usuario"


@pytest.mark.django_db
def test_mei_nao_pode_ter_segundo_empregado(tenant_mei, fakes):
    AdmitirEmpregado().executar(dados(), hoje=HOJE)
    with pytest.raises(DomainError) as erro:
        AdmitirEmpregado().executar(dados(cpf="111.444.777-35"), hoje=HOJE)
    assert erro.value.codigo == "limite_mei"


@pytest.mark.django_db
def test_salario_abaixo_do_minimo(tenant_mei):
    with pytest.raises(DomainError) as erro:
        AdmitirEmpregado().executar(dados(salario=Decimal("1000")), hoje=HOJE)
    assert erro.value.codigo == "abaixo_do_piso"
