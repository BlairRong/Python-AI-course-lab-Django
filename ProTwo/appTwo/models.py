from django.db import models

# Create your models here.

class User(models.Model):
    first_name = models.CharField(max_length=128)
    last_name = models.CharField(max_length=128)
    email = models.EmailField(max_length=254,unique=True)

    def __str__(self):    #1.13 deepseek add
        return f"{self.first_name}{self.last_name}"