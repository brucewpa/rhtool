from django.contrib import admin

from apps.escalas.models import EscalaModel, MarcacaoPonto, TurnoModel


class TurnoInline(admin.TabularInline):
    model = TurnoModel
    extra = 0
    exclude = ("empregador",)


@admin.register(EscalaModel)
class EscalaAdmin(admin.ModelAdmin):
    list_display = ("nome", "empregado_id", "status", "valida_a_partir", "empregador")
    list_filter = ("status",)
    inlines = [TurnoInline]

    def get_queryset(self, request):
        return EscalaModel.todos.all()


@admin.register(MarcacaoPonto)
class MarcacaoPontoAdmin(admin.ModelAdmin):
    list_display = ("empregado_id", "tipo", "momento", "ajuste_aprovado")

    def get_queryset(self, request):
        return MarcacaoPonto.todos.all()
