from django.shortcuts import render
from .forms import PersonForm

# Create your views here.
def display_form(request):
        form = PersonForm()
        return render(request, 'demo/form.html', {'form': form})