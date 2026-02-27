"""
URL configuration for loginlab_members project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from basic_app import views #1.15
from django.conf import settings #1.15 deepseek
from django.conf.urls.static import static #1.15 deepseek 

urlpatterns = [
    path('', views.index, name='index'), #1.15
    path('admin/', admin.site.urls), 
    path('basic_app/', include('basic_app.urls')), #1.15
    path('login/',views.user_login, name='user_login'), #deepseek 更改
    path('logout/',views.user_logout, name='logout'),
    path('profile/',views.my_profile,name='profile'), #my_profile 和 views.py 里的函数名一样

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
