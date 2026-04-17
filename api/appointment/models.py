from django.db import models
from django.utils.translation import gettext_lazy as _

from patients.models import Patient

# Create your models here.
class Appointment(models.Model):
    class StatusChoice(models.TextChoices):
        PENDING = "PENDING", _("Pending")
        CONFIRMED = "CONFIRMED", _("Confirmed")
        CANCELLED = "CANCELLED", _("Cancelled")
        COMPLETED = "COMPLETED", _("Completed")

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="appointments"
    )
    date_time = models.DateTimeField(auto_now_add=True)
    reason = models.TextField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=StatusChoice.choices,
        default=StatusChoice.PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.name} - {self.date} {self.time}"