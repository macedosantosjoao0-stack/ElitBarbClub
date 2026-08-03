from django.urls import path
from . import views

app_name = 'membros'

urlpatterns = [
    # Home / Listar membros
    path('', views.listar_membros, name='home'),
    
    # Membros
    path('criar/', views.criar_membro, name='criar_membro'),
    
    # Serviços
    path('servicos/', views.servicos, name='servicos'),
    
    # Sobre
    path('sobre/', views.sobre, name='sobre'),
]

urlpatterns = [
    path('', views.listar_membros, name='home'),
    path('criar/', views.criar_membro, name='criar_membro'),
    path('servicos/', views.servicos, name='servicos'),
    path('sobre/', views.sobre, name='sobre'),
    path('deletar/<int:id>/', views.deletar_membro, name='deletar_membro'),  # NOVA URL
]