from django.urls import path
from . import views

urlpatterns = [
    path("rdvs/", views.listRdvs.as_view(), name="listRDV"),
    path("add/", views.addRdv.as_view(), name="addRDV"),
]