from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from ManageCash.models import *


class RegistrationForm(UserCreationForm):
    class Meta:
        model = CustomUserModel
        fields = ['username','email','password1','password2']

class LoginForm(AuthenticationForm):
    pass

class TransactionForm(forms.ModelForm):
    class Meta:
        model = TransactionModel
        fields = '__all__'
        exclude = ['user']
        widgets = {
            'datetime': forms.DateTimeInput(attrs={'type':'datetime-local'})
        }
