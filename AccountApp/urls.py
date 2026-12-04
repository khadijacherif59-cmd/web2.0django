from django.urls import path
from .views import doctorList, home
urlpatterns = [
    #path(route,methode,name)
    path("home/", home, name="appAccount_home"),
    path("doctors/", doctorList, name="appAccount_doctorList"),
]