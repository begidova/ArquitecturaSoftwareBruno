from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def vista1(request):
    return HttpResponse("Hola mundo")

def vista2(request):
    return HttpResponse("Hola Bruno")

def vista3(request):
    return HttpResponse("Adios mundo")