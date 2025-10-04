from django.contrib import admin

from .models import Register, Doctors, Appointment, Contact, Login, Patient

# Register your models here.
admin.site.register(Register)
admin.site.register(Doctors)
admin.site.register(Appointment)
admin.site.register(Contact)
admin.site.register(Login)
admin.site.register(Patient)
