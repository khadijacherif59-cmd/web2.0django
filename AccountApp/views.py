from django.shortcuts import render
from django.http import HttpResponse
from AccountApp.models import Doctor

# Create your views here.
def home(request):
    return HttpResponse("<h1>Bienvenue dans notre application de gestion de cabinet médical</h1>")

def doctorList(request):
    doctorList=Doctor.objects.all()
    return render(request, "Account/doctor_list.html", {"doctors":doctorList})

def doctorDetail(request, doctor_id):
    doctor=Doctor.objects.get(id=doctor_id)
    return render(request, "Account/doctor_detail.html", {"doctor":doctor})

def doctorListView(request):
    doctorList=Doctor.objects.all()
    return render(request, "Account/doctor_list.html", {"doctors":doctorList})

def doctorDetailView(request, pk):
    doctor=Doctor.objects.get(id=pk)
    return render(request, "Account/doctor_detail.html", {"doctor":doctor})
