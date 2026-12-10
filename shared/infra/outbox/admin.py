from django.contrib import admin

from shared.infra.outbox.models import MensagemOutbox


@admin.register(MensagemOutbox)
class MensagemOutboxAdmin(admin.ModelAdmin):
    list_display = ("tipo", "status", "tentativas", "empregador_id", "criado_em")
    list_filter = ("status", "tipo")
    search_fields = ("chave_idempotencia",)
    readonly_fields = ("payload", "ultimo_erro")
