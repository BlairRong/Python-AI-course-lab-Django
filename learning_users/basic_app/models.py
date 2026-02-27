from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class UserProfileInfo(models.Model): #this is the website the user working on their portfolio project

    user = models.OneToOneField(User, on_delete=models.CASCADE) #1.14 deepseek add on_delete
 
    portfolio_site = models.URLField(blank=True)

    profile_pic = models.ImageField(upload_to='profile_pics',blank=True) #profile 拼写注意 不要出错

    def __str__(self):
        return self.user.username