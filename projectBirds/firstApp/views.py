from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    context = {}
    return render(request,"firstApp/home.html", context)

def about(request):
    context = {}
    return render(request,"firstApp/about.html", context)

def contacts(request):
    context = {}
    return render(request,"firstApp/contacts.html", context)


