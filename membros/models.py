from django.db import models
from django.contrib.auth.models import User

class Servico(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    duracao = models.IntegerField()
    ativo = models.BooleanField(default=True)
    imagem = models.ImageField(upload_to='servicos/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.nome} - R$ {self.preco}"

class Profissional(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    especialidade = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)
    
    def __str__(self):
        return self.nome

class Cliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    telefone = models.CharField(max_length=20)
    endereco = models.CharField(max_length=300, blank=True)
    data_nascimento = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return self.user.username

class Agendamento(models.Model):
    STATUS_CHOICES = [
        ('AG', 'Aguardando'),
        ('CO', 'Confirmado'),
        ('CA', 'Cancelado'),
        ('RE', 'Realizado'),
    ]
    
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    profissional = models.ForeignKey(Profissional, on_delete=models.CASCADE)
    servico = models.ForeignKey(Servico, on_delete=models.CASCADE)
    data_hora = models.DateTimeField()
    status = models.CharField(max_length=2, choices=STATUS_CHOICES, default='AG')
    observacoes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.cliente} - {self.servico} - {self.data_hora}"

class Membros(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=15, blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.firstname} {self.lastname}"