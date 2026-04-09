from django.contrib import admin

from ehospitalapp.models import *




# Register your models here.
admin.site.register(Patient)

admin.site.register(Doctor)

admin.site.register(Appointment)

admin.site.register(Staff)

admin.site.register(Transaction)


