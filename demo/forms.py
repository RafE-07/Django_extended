from django import forms
from django.contrib.auth.models import User 



class LoginForm(forms.Form):
    username = forms.CharField(max_length=150,widget=forms.TextInput(attrs={'placeholder': 'Username', 'class': 'form-input'})   )
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password', 'class': 'form-input'}))