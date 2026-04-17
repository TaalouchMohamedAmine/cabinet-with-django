from django.db import models

# Create your models here.
from django.db import models
from django.utils.translation import gettext_lazy as _
# Create your models here.
class Patient(models.Model):
    class GenderChoice(models.TextChoices):
        HOMME = "H", _("Homme")
        FEMME = "F", _("Femme")
    name = models.CharField(max_length=150)
    cin = models.CharField(max_length=8 , unique=True)
    date_naissance = models.DateField(null=True , blank= True)
    phone = models.CharField(max_length=20)
    address = models.TextField(null=True , blank= True)
    taille = models.FloatField(null=True , blank= True)
    poids =models.FloatField(null=True , blank= True)
    gender = models.CharField(max_length=10,choices=GenderChoice)
    has_insurance = models.BooleanField(default=False)
    historique_medical = models.TextField(null = True , blank= True)

        