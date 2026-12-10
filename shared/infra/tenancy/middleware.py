"""Descobre o empregador (tenant) da requisição e ativa o contexto + RLS.

Regra do esqueleto: header `X-Empregador-ID`, aceito só se o usuário for membro.
Troque por claim de JWT quando a autenticação estiver definida.
"""

from shared.infra.tenancy.context import com_acesso_total, usando_tenant


class TenantMiddleware:
    HEADER = "HTTP_X_EMPREGADOR_ID"

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/admin/") and getattr(request.user, "is_staff", False):
            # Painel de operação: equipe interna enxerga todos os clientes
            with com_acesso_total():
                return self.get_response(request)

        empregador_id = self._resolver(request)
        request.empregador_id = empregador_id
        with usando_tenant(empregador_id):
            return self.get_response(request)

    def _resolver(self, request) -> int | None:
        valor = request.META.get(self.HEADER)
        user = getattr(request, "user", None)
        if not valor or not valor.isdigit() or not (user and user.is_authenticated):
            return None
        from apps.empregadores.infrastructure.repositories import usuario_e_membro

        return int(valor) if usuario_e_membro(user.id, int(valor)) else None
