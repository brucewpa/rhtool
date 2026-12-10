"""Row-Level Security do PostgreSQL.

Duas camadas de proteção contra vazamento entre clientes:
1. TenantManager filtra pelo tenant atual no ORM (models.py).
2. RLS no banco: mesmo um SQL cru só enxerga linhas do tenant de `app.tenant_id`.

Em produção o usuário da aplicação NÃO pode ser dono das tabelas nem superusuário,
senão o Postgres ignora o RLS (por isso usamos FORCE ROW LEVEL SECURITY).
"""

from __future__ import annotations

from django.db import connection, migrations


def aplicar_na_conexao(valor: str) -> None:
    """valor = id do empregador, "" (nenhum) ou "*" (acesso total)."""
    if connection.vendor != "postgresql":
        return
    with connection.cursor() as cur:
        cur.execute("SELECT set_config('app.tenant_id', %s, false)", [valor])


class HabilitarRLS(migrations.RunSQL):
    """Operação de migração: liga o RLS numa tabela com coluna empregador_id.

    Uso numa migração:  operations = [..., HabilitarRLS("pessoas_empregado")]
    Em SQLite (testes) não faz nada.
    """

    def __init__(self, tabela: str) -> None:
        politica = f"{tabela}_isolamento_tenant"
        super().__init__(
            sql=[
                f"ALTER TABLE {tabela} ENABLE ROW LEVEL SECURITY;",
                f"ALTER TABLE {tabela} FORCE ROW LEVEL SECURITY;",
                f"CREATE POLICY {politica} ON {tabela} USING ("
                f"current_setting('app.tenant_id', true) = '*' "
                f"OR empregador_id::text = current_setting('app.tenant_id', true));",
            ],
            reverse_sql=[
                f"DROP POLICY IF EXISTS {politica} ON {tabela};",
                f"ALTER TABLE {tabela} DISABLE ROW LEVEL SECURITY;",
            ],
        )

    def database_forwards(self, app_label, schema_editor, from_state, to_state):
        if schema_editor.connection.vendor == "postgresql":
            super().database_forwards(app_label, schema_editor, from_state, to_state)

    def database_backwards(self, app_label, schema_editor, from_state, to_state):
        if schema_editor.connection.vendor == "postgresql":
            super().database_backwards(app_label, schema_editor, from_state, to_state)
