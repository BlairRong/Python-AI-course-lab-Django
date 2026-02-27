from django.contrib import admin
from AppTwo.models import AccessRecord, Topic, Webpage
# Register your models here.
# django admin

admin.site.register(AccessRecord)
admin.site.register(Topic)
admin.site.register(Webpage)
