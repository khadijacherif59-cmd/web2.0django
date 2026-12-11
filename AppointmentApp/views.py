from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, createView
from .models import Appointment
from .forms import rdvFormModel
# Create your views here.

class rdvListView(ListView):
    model = Appointment
    template_name = "rdvs/rdv_list.html"
    context_object_name = "rdvs"

def listRdvs(request):
    rdvs = Appointment.objects.all().order_by('appointment_date')
    context = {
        'rdvs': rdvsList
    }
    return render(request, "rdvs/rdv_list.html", context)

class rdvsListView(ListView):
    model = Appointment
    template_name = "rdvs/rdv_list.html"
    context_object_name = "rdvs"
    def get_queryset(self):
        #return Appointment.objects.all().exclude(status='cancelled').order_by('appointment_date')
        return Appointment.objects.all().filter(status='confirmed').order_by('appointment_date')

class addRdv(createView):
    model = Appointment
    form_class = rdvFormModel
    #fields = ["reason", "appointment_date", "doctor", "patient", "status"]
    #fields=("__all__")
    template_name = "rdvs/rdv_form.html"
    success_url = reverse_lazy("listRDV")
    