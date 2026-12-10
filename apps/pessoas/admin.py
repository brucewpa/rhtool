from django.contrib import admin

from apps.pessoas.models import EmpregadoModel


@admin.register(EmpregadoModel)
class EmpregadoAdmin(admin.ModelAdmin):
    list_display = ("nome", "cargo", "situacao", "empregador", "data_inicio")
    list_filter = ("situacao",)
    search_fields = ("nome", "cpf")

    def get_queryset(self, request):
        # O admin é da operação: enxerga todos os tenants.
        return EmpregadoModel.todos.select_related("empregador")
