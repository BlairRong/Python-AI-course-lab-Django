from django.shortcuts import render
from django.http import HttpResponse
from AppTwo.models import Topic, Webpage, AccessRecord      #1.12


def index(request):                                         #1.7creare index view returns <em>My Second App </em>
    webpage_list =   #1.12                                                      #1.7 return HttpResponse("<em>My Second App </em>")   #can be 'hello world'
   
   
   
   
    """
    my_dict = {
        "welcome_message": "Welcome to our Django Class!",
        "course_name": "PYTHON and AI",
        "students_today": 30, 
        "My_name": "Siying Rong"      
    }  """

    return render(request, 'index.html',context=my_dict)                          
