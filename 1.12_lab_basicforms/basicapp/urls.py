from django.urls import path #1.12 new add conf
from basicapp import views  #1.12 new add

urlpatterns = [
    path('', views.home_view, name='home'), #new add
    path('formpage/',views.ticket_view, name='ticket_view'),
]
    