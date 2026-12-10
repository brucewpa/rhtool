from apps.empregadores.domain.tipos import PerfilEmpregador, TipoEmpregador


def test_domestico_nao_usa_webservice():
    assert not PerfilEmpregador(1, "Casa", TipoEmpregador.DOMESTICO).envia_por_webservice
    assert PerfilEmpregador(2, "MEI", TipoEmpregador.MEI).limite_de_empregados == 1
