# Arquitetura

## Visão geral

```mermaid
flowchart LR
    subgraph Clientes
        WEB[Web Next.js]
        APP[App React Native]
    end
    WEB & APP -->|OpenAPI| API[config/api.py<br/>Django Ninja]
    API --> P[pessoas] & E[escalas] & F[folha] & O[obrigacoes]
    P -->|outbox| I[integracoes]
    E -->|outbox| I
    I -->|port| ES[(eSocial webservice)]
    I -->|port| CP[Copiloto gov.br]
    I -->|port| WA[(WhatsApp)]
    subgraph Banco
        PG[(PostgreSQL + RLS)]
    end
    P & E & F & O & I --> PG
    W[Celery worker/beat] --> I & O
```

## Camadas dentro de cada app

```mermaid
flowchart TB
    api[api/ — rotas e schemas] --> application[application/ — casos de uso]
    application --> domain[domain/ — regras em Python puro]
    application --> infrastructure[infrastructure/ — models e repositórios]
    infrastructure --> domain
```

`domain/` não depende de nada. Isso deixa as regras trabalhistas testáveis em milissegundos e
fáceis de revisar com um contador.

## Decisões

| Decisão | Onde | Por quê |
|---|---|---|
| Monólito modular, 1 app por contexto | `apps/` | Um deploy só no começo, fronteiras claras para separar depois |
| Sem fat model | `domain/` + `application/` | Models só guardam dados; regras ficam testáveis sem banco |
| Regras com vigência + Strategy | `shared/domain/vigencia.py` | Lei muda por data (44 h → 42 h → 40 h) sem `if` espalhado |
| Multi-tenant com `empregador_id` + RLS | `shared/infra/tenancy/` | Duas barreiras contra vazamento entre clientes |
| Outbox | `shared/infra/outbox/` | Ação e evento na mesma transação; eSocial fora do ar não perde nada |
| Hexagonal nas integrações | `apps/integracoes/ports.py` | Mudança de leiaute do governo só mexe no adapter |
| Máquina de estados do evento | `apps/integracoes/domain/evento_esocial.py` | Usuário vê rascunho → enviado → aceito/rejeitado com motivo |
| Copiloto para doméstico | `adapters/esocial/copiloto.py` | Não existe webservice do eSocial para empregador doméstico |
| Sem FK entre contextos | ex.: `EscalaModel.empregado_id` | Contextos podem virar serviços sem migração dolorosa |

## Multi-tenant e RLS

1. `TenantMiddleware` lê o empregador da requisição e chama `usando_tenant(id)`.
2. `usando_tenant` guarda o id num `ContextVar` e executa `set_config('app.tenant_id', id)` no Postgres.
3. `Model.objects` (TenantManager) filtra por `empregador_id`; `Model.todos` não filtra.
4. A política RLS de cada tabela só mostra linhas do `app.tenant_id` (ou todas, se `'*'`,
   usado por `com_acesso_total()` no admin e nos workers).

⚠️ Em produção o usuário do banco da aplicação **não** pode ser superusuário. Crie um papel
dono das tabelas (para migrar) e outro só com DML para a aplicação.

## Fluxo da admissão (UC01)

```mermaid
sequenceDiagram
    participant U as Empregador
    participant API as pessoas/api
    participant UC as AdmitirEmpregado
    participant DB as Postgres
    participant W as Worker (outbox)
    participant ES as eSocial
    U->>API: POST /api/pessoas/empregados
    API->>UC: executar(dados)
    UC->>UC: valida piso, limite MEI, prazo
    UC->>DB: INSERT empregado + INSERT outbox (mesma transação)
    API-->>U: 201 Criado
    W->>DB: lê outbox pendente
    alt MEI / empresa
        W->>ES: S-2200 (webservice)
        ES-->>W: protocolo
    else Doméstico
        W->>DB: evento "aguardando_usuario" (copiloto)
    end
```
