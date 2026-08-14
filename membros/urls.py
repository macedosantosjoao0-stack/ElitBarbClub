from django.urls import path
from . import views

app_name = 'membros'

urlpatterns = [
    path('editar/<int:id>/', views.editar_membro, name='editar_membro'),
    path('', views.listar_membros, name='home'),
    path('criar/', views.criar_membro, name='criar_membro'),
    path('editar/<int:id>/', views.editar_membro, name='editar_membro'),  # ← ADICIONAR!
    path('servicos/', views.servicos, name='servicos'),
    path('sobre/', views.sobre, name='sobre'),
    path('deletar/<int:id>/', views.deletar_membro, name='deletar_membro'),
]