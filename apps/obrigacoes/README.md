# obrigacoes

O painel "o que vence este mês": guias, prazos do eSocial e lembretes.

- `domain/calendario.py` — regra de vencimento por tipo de guia (DAE doméstico, DAE MEI, FGTS Digital).
- `application/services.py` — gera as obrigações do mês e lista para o painel.
- `tasks.py` — lembrete diário por WhatsApp/e-mail (via port `Mensageria`).

TODO: feriados nacionais/estaduais/municipais no cálculo de dia útil.
