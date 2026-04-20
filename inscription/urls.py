from django.urls import path
from . import views





urlpatterns = [
    path('homeinscription/', views.homeinscription, name='homeinscription'),
    
    path('centre/', views.centre_create, name='centre_create'),
    path('demandeur/', views.demandeur_create, name='demandeur_create'),
    path('api/demandeurs/create/', views.DemandeurCreateAPIView.as_view(), name='demandeur-create'),

]