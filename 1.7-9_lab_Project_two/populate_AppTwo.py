import os     #1.9new add whole page
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Project_two.settings')

import django
django.setup()

import random
from AppTwo.models import AccessRecord, Webpage, Topic
from faker import Faker

fakegen = Faker()
topics = ['Search', 'Social', 'Marketplace', 'News', 'Games']


def add_topic(): #create function
    t = Topic.objects.get_or_create(top_name=random.choice(topics))[0] #create a topic, return a tuple, that's why have [0]here
    t.save()
    return t 

def populate(N=5):  #assume have 5 records

    for entry in range(N):
        #get the topic for the entry
        top = add_topic()

        fake_url = fakegen.url()
        fake_date = fakegen.date()
        fake_name = fakegen.company()
       
        #create the new webpage entry
        webpg = Webpage.objects.get_or_create(topic=top, url=fake_url, name = fake_name)[0]

        #create a fake access record for that webpage
        acc_rec = AccessRecord.objects.get_or_create(name=webpg, date=fake_date)[0]

if __name__ =='__main__':     #main function
    print('Populating script!')
    populate(20)  #give 20 records
    print("populating complete!")

