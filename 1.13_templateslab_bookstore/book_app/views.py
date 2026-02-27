from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request,'book_app/index.html')

def book(request):
    return render(request,'book_app/book.html')

def about(request):
    return render(request,'book_app/about.html')