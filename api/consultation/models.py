from django.db import models
from django.utils.translation import gettext_lazy as _

from appointment.models import Appointment
from patients.models import Patient

class Consultation(models.Model):
    class ConsultationStatus(models.TextChoices):
        EN_COURS = "EN_COURS", _("En cours")
        TERMINEE = "TERMINEE", _("Terminée")
        ANNULEE = "ANNULEE", _("Annulée")

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="consultations"
    )
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="consultation"
    )

    date_consultation = models.DateTimeField(auto_now_add=True)
    motif = models.TextField(null=True, blank=True)
    diagnostic = models.TextField(null=True, blank=True)
    traitement = models.TextField(null=True, blank=True)
    notes_medicales = models.TextField(null=True, blank=True)

    statut = models.CharField(
        max_length=20,
        choices=ConsultationStatus.choices,
        default=ConsultationStatus.EN_COURS
    )

    def __str__(self):
        return f"Consultation - {self.patient.name} ({self.date_consultation.date()})"
