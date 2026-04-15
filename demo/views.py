from django.shortcuts import render, get_object_or_404
from .forms import BookForm, PersonForm
from django.http import JsonResponse
from .models import book

# Create your views here.
def display_form(request):
        form = PersonForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
                first_name = form.cleaned_data.get("first_name")
                email = form.cleaned_data.get("email")
                age = form.cleaned_data.get("age")
                address = form.cleaned_data.get("address")
                return JsonResponse({
                        "first_name": first_name,
                        "email": email,
                        "age": age,
                        "address": address
                })
            # Process the form data here (e.g., save to database)
        return render(request, 'demo/form.html', {'form': form})


def display_book_form(request):
        form = BookForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
                form.save()  # Save the book instance to the database
                return JsonResponse({"message": "Book saved successfully!"})
        return render(request, 'demo/book_form.html', {'form': form})


def display_single_book(request,book_id):
        book_instance = get_object_or_404(book, id=book_id)
        return render(request, 'demo/single_book.html', {'book': book_instance})