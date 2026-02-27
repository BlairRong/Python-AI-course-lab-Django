from django.db import models
from django.contrib.auth.models import User #1.15
# Create your models here.


class UserProfileInfo(models.Model):

    user = models.OneToOneField(User,on_delete=models.CASCADE) #1.15 on_delete=models.CASCADE 和老师不一样 新加的

    portfolio_site = models.URLField(blank=True)

    profile_pic = models.ImageField(upload_to='profile_pics', blank=True)

    def __str__(self):
        return self.user.username