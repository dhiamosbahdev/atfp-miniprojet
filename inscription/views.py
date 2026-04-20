from django.shortcuts import redirect, render 
from .forms import CentreForm, DemandeurForm
from .models import  Demandeur
from rest_framework import generics
from .serializers import DemandeurSerializer

def centre_create(request):
    if request.method == 'POST':
        form = CentreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('centre_create')
    else:
        form = CentreForm()

    return render(request, 'creation/centre.html', {'centreform': form})

def demandeur_create(request):
    if request.method == 'POST':
        form = DemandeurForm(request.POST)
        if form.is_valid():
            form.save()         
            return redirect('demandeur_create')
    else:
        form = DemandeurForm()

    return render(request, 'creation/demandeur.html', {'demandeurform': form})

def homeinscription(request):
    return render(request, 'inscriptionhome.html')



# Create your views here.
#api rest framework



class DemandeurCreateAPIView(generics.ListCreateAPIView):
    queryset = Demandeur.objects.all()
    serializer_class = DemandeurSerializer
    