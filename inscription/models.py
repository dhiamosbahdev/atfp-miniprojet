from django.db import models

from nomenclature.models import Modelbase,Specialite


class Centre(Modelbase):
    pass


class Demandeur(models.Model):
    nom = models.CharField(max_length=100,blank=False)
    prenom = models.CharField(max_length=100,blank=False)
    date_naissance = models.DateField(blank=False)
    cin =models.IntegerField(blank=False,unique=True)
    username =models.IntegerField(blank=False,unique=True)
    adresse = models.CharField(max_length=200,blank=False)
    mobile =models.IntegerField(blank=False)
    mobile_parent =models.IntegerField(blank=False)
    created_at = models.DateTimeField(auto_now_add=True)    
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.username} - {self.nom}"


class Offres(models.Model):
    centre = models.ForeignKey(Centre, on_delete=models.CASCADE)
    specialite = models.ForeignKey(Specialite, null=True, on_delete=models.SET_NULL)
    
      
class Condidature(models.Model):
    demandeur = models.ForeignKey(Demandeur, on_delete=models.CASCADE)
    offre = models.ForeignKey(Offres, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

# Create your models here.
