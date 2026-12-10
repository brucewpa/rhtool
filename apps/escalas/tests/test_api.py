import pytest


@pytest.mark.django_db
def test_validar_escala_6x1_pela_api(client):
    turnos = [{"dia_semana": d, "inicio": "08:00", "fim": "16:20"} for d in range(6)]
    r = client.post(
        "/api/escalas/validar",
        {"referencia": "2027-01-10", "turnos": turnos},
        content_type="application/json",
    )
    corpo = r.json()
    assert r.status_code == 200
    assert corpo["valida"] is False
    assert {v["codigo"] for v in corpo["violacoes"]} == {"limite_semanal", "folgas"}
