from django.urls import path

from . import views

app_name = 'demo'

urlpatterns = [

    path('login/', views.login_view, name='login'),
    path('home/', views.home, name='home'), 
    path('logout/', views.custom_logout, name='logout'),
]
