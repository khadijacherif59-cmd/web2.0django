from django.contrib import admin
from AccountApp.models import Doctor,Patient,Specialty,User
from AppointmentApp.models import Appointment
# Register your models here.


#ajouter le formulaire du rdv comme un tableau
class appointmentDoctor(admin.StackedInline):
    model=Appointment
    extra=1

class doctorAdmin(admin.ModelAdmin):
    inlines=[appointmentDoctor]

admin.site.register(Doctor,doctorAdmin)
admin.site.register(Patient)
admin.site.register(User)
admin.site.register(Specialty)

