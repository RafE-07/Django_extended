from django import forms
from .models import book



class PersonForm(forms.Form):
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    email= forms.EmailField()
    age = forms.IntegerField(required=False)
    address = forms.CharField(widget=forms.Textarea())  


class BookForm(forms.ModelForm):  
    class Meta:
        model = book
        fields = '__all__' 
        widgets = {
            'published_date': forms.DateInput(attrs={'type': 'date'}),     
        }