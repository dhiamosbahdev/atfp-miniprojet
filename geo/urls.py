from django.urls import path,include
from . import views 
urlpatterns = [
    path('gouvernorat/create/', views.gouvernorat_create, name='gouvernorat_create'),
    path('delegation/create/', views.delegation_create, name='delegation_create'),
    path('municipalite/create/', views.municipalite_create, name='municipaliteform_create'),
]