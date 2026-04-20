from django import forms
from .models import Gouvernorat,Delegation,Municipalite

class GouvernoratForm(forms.ModelForm):
    class Meta:
        model = Gouvernorat
        fields = '__all__'
class DelegationForm(forms.ModelForm):
    class Meta:
        model = Delegation
        fields = '__all__'
        
class MunicipaliteForm(forms.ModelForm):
    class Meta:
        model = Municipalite
        fields = '__all__'
                