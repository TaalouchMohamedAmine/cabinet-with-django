from django.urls import path

from .views import PatientViewSet


urlpatterns = [
	path(
		"patients/",
		PatientViewSet.as_view({"get": "list"}),
		name="list_patients",
	),
	path(
		"patients/create/",
		PatientViewSet.as_view({"post": "create"}),
		name="create_patient",
	),
	path(
		"patients/update/<int:pk>/",
		PatientViewSet.as_view({"put": "update", "patch": "partial_update"}),
		name="update_patient",
	),
	path(
		"patients/detail/<int:pk>/",
		PatientViewSet.as_view({"get": "retrieve"}),
		name="detail_patient",
	),
]
