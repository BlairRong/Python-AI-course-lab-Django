from django import forms #new add
from django.contrib.auth.models import User #new add
from basic_app.models import UserProfileInfo #new add

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput()) #this is hiding the character when the user type their password

    class Meta(): #one to one relationship 
        model = User
        fields = ('username', 'email', 'password')


class UserProfileInfoForm(forms.ModelForm): 
    class Meta(): #collect extra info from users
        model = UserProfileInfo
        fields = ('portfolio_site','profile_pic')



"""
lab
Form section A — Account details (User)
Username
Email
Password (must be hidden as they type)
Form section B — Onboarding details (Profile)
Portfolio/LinkedIn URL (optional)
Profile picture upload (optional)
"""