from django.contrib import admin

from apps.integracoes.models import EventoESocialModel


@admin.register(EventoESocialModel)
class EventoESocialAdmin(admin.ModelAdmin):
    """Painel de suporte: envios com erro aparecem filtrando por 'rejeitado'."""

    list_display = ("tipo", "status", "referencia_id", "protocolo", "empregador", "atualizado_em")
    list_filter = ("status", "tipo")
    search_fields = ("protocolo", "recibo")
    readonly_fields = ("payload", "historico")

    def get_queryset(self, request):
        return EventoESocialModel.todos.select_related("empregador")
