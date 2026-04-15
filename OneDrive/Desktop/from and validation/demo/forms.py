from django import forms




class PersonForm(forms.Form):
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    email= forms.EmailField()
    age = forms.IntegerField()
    address = forms.CharField(widget=forms.Textarea)    
    