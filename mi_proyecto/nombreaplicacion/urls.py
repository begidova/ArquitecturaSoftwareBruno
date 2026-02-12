from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('ruta1', views.vista1, name="hola_mundo"),
    path('ruta2', views.vista2, name="hola_bruno"),
    path('ruta3', views.vista3, name="adios_mundo")
]
