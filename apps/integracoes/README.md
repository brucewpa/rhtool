# integracoes — arquitetura hexagonal

Tudo que fala com governo ou terceiros fica aqui, atrás de **ports** (interfaces).
Quando o governo muda o leiaute, só o **adapter** muda; o resto do sistema não percebe.

```
ports.py                 interfaces (Protocol): ESocialGateway, CopilotoESocial, FgtsDigitalGateway,
                         PagamentoPix, Mensageria
adapters/
  esocial/webservice.py  envio real de XML assinado (MEI/empresa)   ← TODO
  esocial/copiloto.py    passo a passo para o doméstico lançar no gov.br
  fakes.py               implementações em memória (dev e testes)
  whatsapp.py            API oficial do WhatsApp Business           ← TODO
container.py             escolhe o adapter (settings.INTEGRACOES_MODO = fake | real)
domain/evento_esocial.py máquina de estados: rascunho → enviado → processando → aceito | rejeitado
handlers.py              escuta eventos do outbox (ex.: empregado admitido → S-2200)
tasks.py                 consulta lotes em processamento no eSocial
```
