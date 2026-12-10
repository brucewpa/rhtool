# shared/ — núcleo compartilhado

Código usado por mais de um contexto. Regra: **nada aqui conhece um app de negócio**.

- `domain/` — Python puro (sem Django): dinheiro, vigência de regras, erros, documentos (CPF/CNPJ).
- `infra/tenancy/` — multi-tenant: tenant atual, middleware, model base com `empregador_id`, RLS do Postgres.
- `infra/outbox/` — padrão outbox: evento gravado na mesma transação e despachado por um worker Celery.
