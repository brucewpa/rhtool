"""Modo copiloto do eSocial Doméstico (não existe webservice para doméstico).

Gera o passo a passo, campo a campo, com os valores prontos para o usuário copiar.
"""

from __future__ import annotations

from apps.integracoes.domain.evento_esocial import EventoESocial, TipoEvento
from apps.integracoes.ports import PassoCopiloto


class CopilotoDomestico:
    def roteiro(self, evento: EventoESocial) -> list[PassoCopiloto]:
        gerador = {TipoEvento.S2200: self._admissao}.get(evento.tipo)
        if gerador is None:
            raise NotImplementedError(f"Roteiro do copiloto para {evento.tipo} ainda não existe")
        return gerador(evento.payload)

    @staticmethod
    def _admissao(p: dict) -> list[PassoCopiloto]:
        # TODO: conferir nomes de menus/campos com o app eSocial Doméstico atual
        return [
            PassoCopiloto(1, "Entre em login.esocial.gov.br com sua conta gov.br"),
            PassoCopiloto(2, "Abra 'Empregados' > 'Admitir/Cadastrar'"),
            PassoCopiloto(3, "Informe o CPF do empregado", "CPF", p.get("cpf", "")),
            PassoCopiloto(4, "Informe o salário", "Salário contratual", p.get("salario", "")),
            PassoCopiloto(5, "Informe a jornada semanal", "Horas semanais", str(p.get("jornada", ""))),
            PassoCopiloto(6, "Confirme e volte aqui para marcar como concluído"),
        ]
