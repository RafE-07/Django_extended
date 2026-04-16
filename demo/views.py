from django.shortcuts import render ,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .forms import LoginForm


# Create your views here.


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('demo:home')  # Redirect to a home page or dashboard
            else:
                form.add_error(None, 'Invalid username or password')
    else:
        form = LoginForm()
    return render(request, 'demo/login.html', {'form': form})


def home(request):
    user = request.user
    if not user.is_authenticated:
        return redirect('demo:login')
    return render(request, 'demo/home.html')


def custom_logout(request):
    logout(request)
    return redirect('demo:login')