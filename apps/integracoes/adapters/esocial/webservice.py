"""Adapter REAL do webservice do eSocial (MEI e empresas). TODO.

Checklist de implementação:
- Montar o XML do evento conforme o leiaute vigente (versão S-1.x) com lxml.
- Assinar com XMLDSig (signxml) usando o certificado do empregador ou o do produto via procuração.
- Certificado NUNCA no banco: buscar no cofre (AWS KMS / Secrets Manager) em tempo de execução.
- Enviar o lote (SOAP) para o ambiente de settings.ESOCIAL_AMBIENTE (restrita | producao).
- Guardar protocolo; a task `consultar_eventos_em_processamento` busca o recibo depois.
"""

from __future__ import annotations

from apps.integracoes.domain.evento_esocial import EventoESocial
from apps.integracoes.ports import ResultadoLote


class ESocialWebservice:
    def __init__(self, ambiente: str) -> None:
        self.ambiente = ambiente

    def enviar(self, evento: EventoESocial) -> str:
        raise NotImplementedError

    def consultar(self, protocolo: str) -> ResultadoLote:
        raise NotImplementedError
