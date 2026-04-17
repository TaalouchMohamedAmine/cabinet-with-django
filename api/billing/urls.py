from django.urls import path

from .views import BillingViewSet


urlpatterns = [
	path(
		"billings/",
		BillingViewSet.as_view({"get": "list"}),
		name="list_billings",
	),
	path(
		"billings/create/",
		BillingViewSet.as_view({"post": "create"}),
		name="create_billing",
	),
	path(
		"billings/update/<int:pk>/",
		BillingViewSet.as_view({"put": "update", "patch": "partial_update"}),
		name="update_billing",
	),
	path(
		"billings/detail/<int:pk>/",
		BillingViewSet.as_view({"get": "retrieve"}),
		name="detail_billing",
	),
]
