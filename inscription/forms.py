from django import forms
from .models import Centre, Demandeur, Offres

class DemandeurForm(forms.ModelForm):
    class Meta:
        model = Demandeur
        fields = '__all__'

class CentreForm(forms.ModelForm):
    class Meta:
        model = Centre
        fields = '__all__' 
        
        
class OffresForm(forms.ModelForm):
    class Meta:
        model = Offres
        fields = '__all__'  