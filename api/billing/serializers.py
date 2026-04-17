from rest_framework import serializers

from .models import Billing


class BillingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Billing
        fields = [
            "id",
            "patient",
            "consultation",
            "total_amount",
            "amount_paid",
            "payment_status",
            "payment_method",
            "insurance_covered",
            "insurance_amount",
            "billing_date",
            "notes",
        ]
       