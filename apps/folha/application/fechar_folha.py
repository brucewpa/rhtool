"""UC05 Fechar folha do mês — esqueleto.

Passos previstos:
1. Buscar empregados ativos (apps.pessoas.application) e marcações/banco de horas (apps.escalas).
2. Calcular cada rubrica com as Strategies vigentes na competência (domain/calculos).
3. Gravar FolhaMensal + ItemFolha com `regra_aplicada` (auditoria).
4. Ao confirmar: publicar 'folha.folha_confirmada' no outbox → integracoes envia S-1200/S-1210
   e obrigacoes gera as guias (DAE / FGTS Digital).
"""

from datetime import date


class FecharFolha:
    def executar(self, competencia: date) -> int:
        raise NotImplementedError("Implementar no MVP")
