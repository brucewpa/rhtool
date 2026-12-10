import pytest


@pytest.mark.django_db
def test_simulador_publico(client):
    r = client.post(
        "/api/folha/simular-custo",
        {"tipo_empregador": "mei", "salario": "1621.00", "competencia": "2027-01-01"},
        content_type="application/json",
    )
    assert r.status_code == 200
    assert r.json()["encargos_mensais"]["FGTS"] == "129.68"
