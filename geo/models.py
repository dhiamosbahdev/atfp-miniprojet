from django.db import models

class Modelbasegeo(models.Model):
    code = models.CharField(max_length=100, blank=False, unique=True)
    lb_ar = models.CharField(max_length=200, blank=False)
    lb_fr = models.CharField(max_length=200, blank=False)
    lb_en = models.CharField(max_length=200, blank=False)
    creates_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Gouvernorat(Modelbasegeo):
    def __str__(self):
        return f"{self.code} - {self.lb_fr}"


class Delegation(Modelbasegeo):  # ⚠️ نحيينا s (أفضل مفرد)
    gouvernorat = models.ForeignKey(Gouvernorat, on_delete=models.CASCADE)

    def __str__(self):
        return self.lb_fr


class Municipalite(Modelbasegeo):
    delegation = models.ForeignKey(Delegation, on_delete=models.CASCADE)

    def __str__(self):
        return self.lb_fr
