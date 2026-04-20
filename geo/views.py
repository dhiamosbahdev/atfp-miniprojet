from django.shortcuts import redirect, render 
from .forms import GouvernoratForm, DelegationForm, MunicipaliteForm
from .models import Gouvernorat, Delegation, Municipalite


def gouvernorat_create(request):
    if request.method == 'POST':
        form = GouvernoratForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gouvernorat_create')
    else:
        form = GouvernoratForm()

    return render(request, 'creation/gouvernorat.html', {'gouvernoratform': form}) 

def delegation_create(request):
    if request.method == 'POST':
        form = DelegationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('delegation_create')
    else:
        form = DelegationForm()

    return render(request, 'creation/delegation.html', {'delegationform': form})

def municipalite_create(request):
    if request.method == 'POST':
        form = MunicipaliteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('municipalite_create')
    else:
        form = MunicipaliteForm()

    return render(request, 'creation/municipalite.html', {'municipaliteform': form})    
# Create your views here.
