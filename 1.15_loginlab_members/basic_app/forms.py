#1.15 new page for labs
from django import forms 
from django.contrib.auth.models import User 
from basic_app.models import UserProfileInfo

#one to one relationship 
class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = User
        fields = ('username', 'email', 'password')


class UserProfileInfoForm(forms.ModelForm):
    class Meta: #link to userprofileinfo
        model = UserProfileInfo
        fields = ('portfolio_site','profile_pic')



#1.15 lab
#The profile should include the name of the user, profile picture etc.
 