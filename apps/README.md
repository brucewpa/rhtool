# apps/ — um app Django por contexto de negócio

Todo app segue o MESMO formato, para você achar as coisas sem pensar:

```
apps/<contexto>/
├── README.md          o que o contexto faz e quem ele chama
├── apps.py            AppConfig (liga handlers do outbox em ready())
├── models.py          só reexporta infrastructure/models.py (Django procura aqui)
├── admin.py           telas do painel de operação
├── domain/            REGRAS DE NEGÓCIO em Python puro (sem Django). Testável isolado.
├── application/       CASOS DE USO (services). Orquestram domínio + repositório + outbox.
├── infrastructure/    models do ORM e repositórios (tradução ORM <-> domínio)
├── api/               schemas (entrada/saída) e rotas do Django Ninja. Sem regra de negócio.
├── tasks.py           tarefas Celery (quando houver)
├── migrations/
└── tests/
```

## Regras de dependência

1. `domain/` não importa Django nem outro app (só `shared.domain`).
2. `api/` chama `application/`, nunca o ORM direto para escrever.
3. Um app conversa com outro **só** pelo `application/` do outro (a "porta pública") ou por
   eventos do outbox. Nunca importe `models` de outro contexto.
4. Tudo que fala com governo/terceiros passa pelos ports de `apps/integracoes`.

## Contextos

| App | Responsável por |
|-----|-----------------|
| empregadores | a conta do cliente (tenant): família, MEI ou empresa; membros |
| pessoas | empregados, admissão (UC01), desligamento (UC06) |
| escalas | modelos de escala, validação de jornada (42 h / 2 folgas / 11 h), ponto (UC02, UC03) |
| folha | simulador de custo, folha mensal, férias, 13º, rescisão (UC04, UC05) |
| obrigacoes | guias (DAE, FGTS Digital), prazos, calendário e lembretes |
| integracoes | eSocial (webservice e copiloto), FGTS Digital, Pix, WhatsApp; máquina de estados dos eventos |
