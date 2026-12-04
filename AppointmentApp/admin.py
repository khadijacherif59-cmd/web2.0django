from django.contrib import admin
from AppointmentApp.models import Appointment

# Register your models here.
@admin.action(description="Confirm selected appointments")
def confirm_appointments(modeladmin, request, queryset):
    queryset.update(status="CONFIRMED")

@admin.action(description="Cancel selected appointments")
def cancel_appointments(modeladmin, request, queryset):
    queryset.update(status="CANCELLED")

@admin.register(Appointment)
class AppointmentAdminPersonnaliser(admin.ModelAdmin):
    actions=[confirm_appointments]
    list_display=("reason","status","appointment_date","patient","doctor")
    list_filter=("reason","status")
    search_fields=("reason","status","doctor")
    ordering=("appointment_date",)
    list_per_page=2
    list_editable=("status","appointment_date")
    readonly_fields=("created_at","updated_at")
    fieldsets=(
        ("rdv info",{"fields":("reason","status")}),
        ("rdv date",{"fields":("appointment_date","duration_minutes")}),
        ("doctor/patient",{"fields":("doctor","patient")}),
    )