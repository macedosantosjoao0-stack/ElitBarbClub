from django import forms
from .models import Membros

class MembrosForm(forms.ModelForm):
    class Meta:
        model = Membros
        fields = ['firstname', 'lastname', 'email', 'telefone']
        labels = {
            'firstname': 'Nome',
            'lastname': 'Sobrenome',
            'email': 'E-mail',
            'telefone': 'Telefone',
}
        widgets = {
            'firstname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu nome'}),
            'lastname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu sobrenome'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu e-mail'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu telefone'}),
}