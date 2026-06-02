from django.contrib import admin
from .models import Contato, Categoria


@admin.register(Contato)
class ContatoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'email', 'categoria', 'criado_em')
    search_fields = ('nome', 'email')
    list_filter = ('categoria', 'criado_em')


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'categoria')
    search_fields = ('categoria',)