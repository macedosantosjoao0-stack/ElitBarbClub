from django import forms
from .models import Membros

class MembrosForm(forms.ModelForm):
    class Meta:
        model = Membros
        fields = ['firstname', 'lastname', 'email', 'telefone']