from django.urls import path
from . import views

urlpatterns = [
    path('species/', views.species, name='second-species'),
    path('location/', views.location, name='second-location'),
    path('sponsor/', views.sponsor, name='second-sponsor')
]