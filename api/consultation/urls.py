from django.urls import path

from .views import ConsultationViewSet


urlpatterns = [
	path(
		"consultations/",
		ConsultationViewSet.as_view({"get": "list"}),
		name="list_consultations",
	),
	path(
		"consultations/create/",
		ConsultationViewSet.as_view({"post": "create"}),
		name="create_consultation",
	),
	path(
		"consultations/update/<int:pk>/",
		ConsultationViewSet.as_view({"put": "update", "patch": "partial_update"}),
		name="update_consultation",
	),
	path(
		"consultations/detail/<int:pk>/",
		ConsultationViewSet.as_view({"get": "retrieve"}),
		name="detail_consultation",
	),
]
