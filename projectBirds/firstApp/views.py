from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    context = {}
    return render(request,"firstApp/home.html", context)

def about(request):
    context = {}
    return render(request,"firstApp/about.html", context)

def species(request):
    context = {}
    return render(request,"firstApp/species.html", context)

def location(request):
    context = {}
    return render(request,"firstApp/location.html", context)

def sponsor(request):
    context = {}
    return render(request,"firstApp/sponsor.html", context)


