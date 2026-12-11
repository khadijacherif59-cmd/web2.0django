from django.urls import path
from . import views
urlpatterns = [
    #path(route,methode,name)
    path("home/", views.home, name="appAccount_home"),
    path("doctors/", views.doctorList, name="appAccount_doctorList"),
    path("doctorsLV", views.doctorListView.as_view(), name="doctorsLV"),
    path("doctors/<int:doctor_id>/", views.doctorDetail, name="doctorDetails"),
    path("doctorsLV/<int:pk>/", views.doctorDetailView.as_view(), name="doctorDetailsLV"),
]