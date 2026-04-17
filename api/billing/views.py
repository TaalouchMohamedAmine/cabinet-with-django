from rest_framework import viewsets

from .models import Billing
from .serializers import BillingSerializer


class BillingViewSet(viewsets.ModelViewSet):
	queryset = Billing.objects.all().select_related("patient", "consultation")
	serializer_class = BillingSerializer
