from django.urls import path
from . import views 
app_name = 'demo'

urlpatterns = [
path('form/', views.display_form, name='display_form'), 
path('book_form/', views.display_book_form, name='display_book_form'),
path('book/<int:book_id>/', views.display_single_book, name='display_single_book'),

]
