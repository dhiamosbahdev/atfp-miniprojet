from django.db import models

class Modelbase(models.Model):
    code= models.CharField(max_length=100,blank=False,unique=True)
    lb_ar = models.CharField(max_length=200,blank=False)
    lb_fr = models.CharField(max_length=200,blank=False)
    lb_en = models.CharField(max_length=200,blank=False)
    creates_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
    
        abstract = True
        
class secteur(Modelbase):

    def __str__(self):
        return f"{self.code} - {self.lb_fr}"
    
class diplome(Modelbase):
    poid=models.PositiveBigIntegerField()   
      
class Specialite(Modelbase):
    secteur = models.ForeignKey(secteur,on_delete=models.CASCADE)
    diplome = models.ForeignKey(diplome,on_delete=models.CASCADE)
     
     
class Sous_secteur(Modelbase):
    secteur = models.ForeignKey(secteur,on_delete=models.CASCADE)
# Create your models here.
