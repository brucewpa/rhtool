from django.contrib import admin

from apps.obrigacoes.models import Obrigacao


@admin.register(Obrigacao)
class ObrigacaoAdmin(admin.ModelAdmin):
    list_display = ("tipo", "competencia", "vencimento", "status", "empregador")
    list_filter = ("status", "tipo")

    def get_queryset(self, request):
        return Obrigacao.todos.select_related("empregador")
