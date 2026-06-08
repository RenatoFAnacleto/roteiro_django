from django.contrib import admin

from .models import Mensagem

# Register your models here.

@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ("titulo", "escrita_em")
    search_fields = ("titulo", "conteudo")
