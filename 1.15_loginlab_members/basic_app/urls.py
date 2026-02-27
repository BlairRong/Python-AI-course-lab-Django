#1.15 new page 
from django.urls import path #1.15 difference to teacher 
from basic_app import views 

#TEMPLATE URLS!

app_name = 'basic_app'

urlpatterns = [
    path('register/', views.register, name='register'),
]