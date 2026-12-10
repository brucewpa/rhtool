from django.contrib import admin

from apps.empregadores.models import Empregador, Membro


class MembroInline(admin.TabularInline):
    model = Membro
    extra = 0


@admin.register(Empregador)
class EmpregadorAdmin(admin.ModelAdmin):
    list_display = ("nome", "tipo", "documento", "ativo", "criado_em")
    list_filter = ("tipo", "ativo")
    search_fields = ("nome", "documento")
    inlines = [MembroInline]
