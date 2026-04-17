from rest_framework import serializers

from .models import Consultation


class ConsultationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consultation
        fields = [
            "id",
            "patient",
            "appointment",
            "date_consultation",
            "motif",
            "diagnostic",
            "traitement",
            "notes_medicales",
            "statut",
        ]
