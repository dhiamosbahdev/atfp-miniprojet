from  django.urls import path,include
from . import views
from .views import secteur_create, diplome_create, soussecteur_create
urlpatterns = [
     path('home/', views.home, name='home'),
    
    path('creationsecteur/', views.secteur_create, name='secteur_create'),
    path('diplomecreation/', views.diplome_create, name='diplome_create'),
    path('soussecteurcreation/', views.soussecteur_create, name='soussecteur_create'),
    path('listesecteur/', views.secteur_list, name='listesecteur'),
    path('listediplome/', views.diplome_list, name='listediplome'),
    path('listesoussecteur/', views.soussecteur_list, name='listesoussecteur'),
    
    path('api/secteurs/create/', views.SecteurCreateAPIView.as_view(), name='secteur-create'),
]