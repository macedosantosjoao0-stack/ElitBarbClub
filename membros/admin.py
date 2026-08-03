from django.contrib import admin
from .models import Servico, Profissional, Cliente, Agendamento

# Registrar Serviço
@admin.register(Servico)
class ServicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'duracao', 'ativo')
    search_fields = ('nome',)

# Registrar Profissional
@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ('nome', 'especialidade', 'ativo')
    search_fields = ('nome',)

# Registrar Cliente
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('user', 'telefone')
    search_fields = ('user__username',)

# Registrar Agendamento
@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'servico', 'profissional', 'data_hora', 'status')
    list_filter = ('status', 'data_hora')
