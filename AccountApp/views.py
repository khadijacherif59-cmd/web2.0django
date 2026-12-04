from django.shortcuts import render
from django.http import HttpResponse
from AccountApp.models import Doctor

# Create your views here.
def home(request):
    return HttpResponse("<h1>Bienvenue dans notre application de gestion de cabinet médical</h1>")

def doctorList(request):
    doctorList=Doctor.objects.all()
    return render(request, "Account/doctor_list.html", {"doctors":doctorList})

