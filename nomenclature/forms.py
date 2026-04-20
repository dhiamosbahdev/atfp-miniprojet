from django import forms
from .models import secteur,Sous_secteur,diplome,Specialite
class SecteurForm(forms.ModelForm):
    class Meta:
        model = secteur
        fields = ['code','lb_ar','lb_fr','lb_en']
class SousSecteurForm(forms.ModelForm):
    class Meta:
        model = Sous_secteur
        fields = [  'code','lb_ar','lb_fr','lb_en','secteur']
class DiplomeForm(forms.ModelForm):
    class Meta:
        model = diplome
        fields = [  'code','lb_ar','lb_fr','lb_en','poid']
class SpecialiteForm(forms.ModelForm):
    class Meta:
        model = Specialite
        fields = [  'code','lb_ar','lb_fr','lb_en','secteur','diplome']
