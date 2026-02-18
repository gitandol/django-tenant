from django.contrib import admin
from home.models import Pessoa

class PessoaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'sobrenome')
    ordering = ('nome', 'sobrenome')
    search_fields = ('nome', 'sobrenome')

admin.site.register(Pessoa, PessoaAdmin)
