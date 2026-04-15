from django.urls import path
from . import views 
app_name = 'demo'

urlpatterns = [
path('form/', views.display_form, name='display_form'), 

]
