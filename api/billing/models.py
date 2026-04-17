from django.db import models
from django.utils.translation import gettext_lazy as _

from consultation.models import Consultation
from patients.models import Patient

class Billing(models.Model):

    class PaymentStatus(models.TextChoices):
        UNPAID = "UNPAID", _("Non payé")
        PARTIAL = "PARTIAL", _("Partiellement payé")
        PAID = "PAID", _("Payé")

    class PaymentMethod(models.TextChoices):
        CASH = "CASH", _("Espèces")
        CARD = "CARD", _("Carte bancaire")
        INSURANCE = "INSURANCE", _("Assurance")
        TRANSFER = "TRANSFER", _("Virement")

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="billings"
    )

    consultation = models.OneToOneField(
        Consultation,
        on_delete=models.CASCADE,
        related_name="billing"
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    amount_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.UNPAID
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        null=True,
        blank=True
    )

    insurance_covered = models.BooleanField(default=False)
    insurance_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    billing_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(null=True, blank=True)

    class Meta:
        ordering = ["-billing_date"]

    def __str__(self):
        return f"Facture #{self.id} - {self.patient.name}"

    def update_payment_status(self):
        """
        Met à jour automatiquement le statut du paiement
        """
        if self.amount_paid >= self.total_amount:
            self.payment_status = self.PaymentStatus.PAID
        elif self.amount_paid > 0:
            self.payment_status = self.PaymentStatus.PARTIAL
        else:
            self.payment_status = self.PaymentStatus.UNPAID
        self.save()
