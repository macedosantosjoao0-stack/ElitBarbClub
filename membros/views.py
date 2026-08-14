from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Membros, Servico
from .forms import MembrosForm

def listar_membros(request):
    """Lista todos os membros com busca"""
    busca = request.GET.get('busca', '')
    
    if busca:
        lista = Membros.objects.filter(
            Q(firstname__icontains=busca) | 
            Q(lastname__icontains=busca) |
            Q(email__icontains=busca)
        ).order_by('firstname')
    else:
        lista = Membros.objects.all().order_by('firstname')
    
    return render(request, 'membros/home.html', {'membros': lista, 'busca': busca})

def criar_membro(request):
    """Cria um novo membro"""
    if request.method == "POST":
        form = MembrosForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('membros:home')
    else:
        form = MembrosForm()
    return render(request, 'membros/criar_membro.html', {'form': form})

def sobre(request):
    """Página sobre a barbearia"""
    return render(request, 'membros/sobre.html')

def servicos(request):
    """Página com todos os serviços"""
    servicos = Servico.objects.filter(ativo=True)
    return render(request, 'membros/servicos.html', {'servicos': servicos})

def deletar_membro(request, id):
    """Deleta um membro"""
    membro = get_object_or_404(Membros, id=id)
    if request.method == "POST":
        membro.delete()
        return redirect('membros:home')
    return redirect('membros:home')

def editar_membro(request, id):
    """Edita um membro existente"""
    membro = get_object_or_404(Membros, id=id)
    
    if request.method == "POST":
        form = MembrosForm(request.POST, instance=membro)
        if form.is_valid():
            form.save()
            return redirect('membros:home')
    else:
        form = MembrosForm(instance=membro)
    
    return render(request, 'membros/editar_membro.html', {'form': form, 'membro': membro})