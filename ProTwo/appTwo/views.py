from django.shortcuts import render
from appTwo.forms import NewUserForm
from django.http import HttpResponse
#from appTwo.models import User

# Create your views here.

def index(request):                                   #homepage 
    return render(request, 'appTwo/index.html')       #appTwo 不要写错

def users(request):

    form = NewUserForm()
    
    if request.method == 'POST':
        form = NewUserForm(request.POST)

        if form.is_valid():
            form.save(commit=True)
            return index(request)
        else:
            print("Error form invalid!")
    return render(request, 'appTwo/users.html',{'form':form})