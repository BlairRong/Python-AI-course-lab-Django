from django.db import models
from django.contrib.auth.models import User #new ass
# Create your models here.


#one to one attribute #new add

class UserProfileInfo(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    portfolio_site = models.URLField(blank=True)  #blank is true means the user doesn't need to fill it out

    profile_pic = models.ImageField(upload_to='profile_pics',blank=True)

    #create the method

    def __str__(self):
        return self.user.username

