from django.shortcuts import render

# Create your views here.
def species(request):
    context = {}
    return render(request,"secondApp/species.html", context)

def location(request):
    context = {}
    return render(request,"secondApp/location.html", context)

def sponsor(request):
    context = {}
    return render(request,"secondApp/sponsor.html", context)
