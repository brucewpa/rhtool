from django.contrib import admin

from apps.folha.models import FolhaMensal, ItemFolha


class ItemInline(admin.TabularInline):
    model = ItemFolha
    extra = 0
    exclude = ("empregador",)


@admin.register(FolhaMensal)
class FolhaMensalAdmin(admin.ModelAdmin):
    list_display = ("competencia", "status", "empregador")
    list_filter = ("status",)
    inlines = [ItemInline]

    def get_queryset(self, request):
        return FolhaMensal.todos.all()
