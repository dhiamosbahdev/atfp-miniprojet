from django.shortcuts import render, redirect
from .forms import SecteurForm,SousSecteurForm,DiplomeForm,SpecialiteForm   
from .models import Sous_secteur, secteur,diplome

from rest_framework import generics
from .serializers import SecteurSerializer

def secteur_create(request):
    if request.method == 'POST':
        form = SecteurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('secteur_create')
    else:
        form = SecteurForm()

    return render(request, 'creation/secteur.html', {'form': form})

def diplome_create(request):
    if request.method == 'POST':
        form = DiplomeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('diplome_create')
    else:
        form = DiplomeForm()

    return render(request, 'creation/diplome.html', {'diplomeform': form}) 

def soussecteur_create(request):
    if request.method == 'POST':
        form = SousSecteurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('soussecteur_create')
    else:
        form = SousSecteurForm()

    return render(request, 'creation/sous_secteur.html', {'soussecteurform': form})

def home(request):
    return render(request, 'home.html') 

def secteur_list(request):
    secteurs = secteur.objects.all()
    return render(request, 'reading/listesecteur.html', {'secteurs': secteurs})
def diplome_list(request):
    diplomes = diplome.objects.all()
    return render(request, 'reading/listediplome.html', {'diplomes': diplomes})
def soussecteur_list(request):
    soussecteurs = Sous_secteur.objects.all()
    return render(request, 'reading/listesoussecteur.html', {'soussecteurs': soussecteurs})


class SecteurCreateAPIView(generics.ListCreateAPIView):
    queryset = secteur.objects.all()
    serializer_class = SecteurSerializer