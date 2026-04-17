from rest_framework import serializers

from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = [
            "id",
            "name",
            "cin",
            "date_naissance",
            "phone",
            "address",
            "taille",
            "poids",
            "gender",
            "has_insurance",
            "historique_medical",
        ]
