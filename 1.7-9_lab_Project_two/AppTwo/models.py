from django.db import models

# Create your models here.
# data models 


class Topic(models.Model):                     #1.9 base model / class 
    top_name = models.CharField(max_length=264, unique = True) #variable name with 264 characters

    def __str__(self):
        return self.top_name
    

    #create two more models
class Webpage(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    name = models.CharField(max_length=264, unique=True)
    url = models.URLField(unique=True)  #name is unique

    def __str__(self):
        return self.name

class AccessRecord(models.Model):
    name = models.ForeignKey(Webpage, on_delete=models.CASCADE)
    date = models.DateField()

    def __str__(self):
        return str(self.date)



#1.12
#First step: in the views.py file we import any models that we will need to 
#second step: use the view to query the models for data that we will need
#third step: pass results deom the model to the template
#fourth step: Edit the template so that it is ready to  accept and display data from the model
#fifth step: map URL to the view

# GET request data from resource
# POST submit data to be processed