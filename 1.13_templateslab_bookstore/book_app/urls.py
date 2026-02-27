from django.urls import path
from book_app import views

#TEMPLATE TAGGING

app_name = 'book_app'

urlpatterns =[
    path('',views.index, name='index'),     #1.13 deepseek add 
    path('book', views.book, name='book'),
    path('about', views.about, name="about"),
]