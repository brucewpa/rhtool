# HR-tool — esqueleto do back-end

SaaS de registro trabalhista para MEI, empregador doméstico e pequenos negócios.
Django 5.2 (LTS) + Django Ninja + PostgreSQL (RLS) + Celery. Monólito modular com DDD.

## Início rápido (VS Code)

1. Abra a pasta no VS Code e aceite instalar as **extensões recomendadas**.
2. Escolha **uma** das opções:
   - **Dev Container** (só precisa do Docker): `Ctrl+Shift+P` → *Dev Containers: Reopen in Container*.
     Postgres, Redis e dependências sobem sozinhos.
   - **Local**:
     ```bash
     cp .env.example .env
     make setup                      # cria .venv e instala tudo
     docker compose up -d db redis   # ou use seu Postgres/Redis
     .venv/bin/python manage.py migrate
     .venv/bin/python manage.py createsuperuser
     ```
3. `F5` → **API + Worker** sobe o Django e o Celery com depurador.
4. Abra http://localhost:8000/api/docs (Swagger) e http://localhost:8000/admin (painel de operação).
5. Testes: aba *Testing* do VS Code, ou `make test` (rodam em SQLite, sem Docker).

## Mapa do código

```
config/            settings por ambiente, URLs, API (Ninja), Celery
shared/            núcleo compartilhado: Dinheiro, vigência de regras, CPF/CNPJ, multi-tenant, outbox
apps/
  empregadores/    o cliente (tenant): família, MEI ou empresa
  pessoas/         empregados e admissão (UC01)
  escalas/         escalas, jornada 42 h / 2 folgas / 11 h, ponto (UC02, UC03)
  folha/           simulador de custo, encargos, férias, 13º (UC04, UC05)
  obrigacoes/      guias, vencimentos, lembretes
  integracoes/     eSocial (webservice e copiloto), FGTS Digital, Pix, WhatsApp
docs/ARQUITETURA.md   as decisões e o porquê
```

Todo app tem as mesmas pastas: `domain/` (regras, Python puro), `application/` (casos de uso),
`infrastructure/` (models e repositórios), `api/` (rotas). Detalhes em [apps/README.md](apps/README.md).

## Receitas do dia a dia

**A lei mudou (ex.: jornada de 40 h)** → registre a nova regra com a data de início em
`apps/escalas/domain/regras_jornada.py`. Nada mais muda; folhas antigas continuam com a regra antiga.

**Novo salário mínimo** → `shared/domain/tabelas_legais.py`.

**Nova alíquota de encargo** → `apps/folha/domain/encargos.py`.

**O governo mudou o leiaute do eSocial** → só `apps/integracoes/adapters/esocial/`.

**Novo caso de uso** → crie `apps/<contexto>/application/<verbo_substantivo>.py`, chame-o de uma rota em
`api/routes.py`, e escreva o teste em `tests/`.

**Um contexto precisa avisar outro** → `publicar("contexto.algo_aconteceu", {...}, chave=...)` dentro da
transação, e no outro app `@ao_receber("contexto.algo_aconteceu")` em `handlers.py`.

**Nova tabela de cliente** → herde de `TenantModel` e acrescente `HabilitarRLS("<tabela>")` na migração.

## Comandos

| Comando | O que faz |
|---|---|
| `make run` | servidor de desenvolvimento |
| `make worker` | Celery worker + beat |
| `make test` | testes |
| `make lint` / `make fmt` / `make types` | ruff e mypy |
| `make up` / `make down` | stack completa no Docker |

## O que ainda é TODO

O esqueleto roda e tem testes, mas estas partes estão só desenhadas:
adapter real do eSocial (XML + assinatura), WhatsApp, FGTS Digital, rescisão, fechamento de folha,
banco de horas, feriados, autenticação (hoje: sessão do Django + header `X-Empregador-ID`) e a data
oficial da jornada de 40 h. Procure por `TODO` no código. Alíquotas marcadas "CONFIRMAR" precisam de
revisão de um contador.
