from django.shortcuts import render
from django.http import HttpResponse
# Create your views  here.
def Home(request):
    return HttpResponse("welcome to home page")
    
def About(request):
    return HttpResponse("welcome to about page")

def Service(request):
    return HttpResponse("welcome to service page")

def Contact(request):
    return HttpResponse("welcome to contact page")
    