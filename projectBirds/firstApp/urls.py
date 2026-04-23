from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='first-home'),
    path('about/', views.about, name='first-about'),
    path('location/', views.species, name='first-species'),
    path('species/', views.location, name='first-location'),
    path('sponsor/', views.sponsor, name='first-sponsor')
]