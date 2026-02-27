from django import forms
from appTwo.models import User
#from django.db import models
#from django.forms import ModelForm #deepseek add

class NewUserForm(forms.ModelForm):
    class Meta:
        model= User
        fields = '__all__' #all is grab all the fields form the model place them into the forms
