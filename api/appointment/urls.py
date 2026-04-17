from django.urls import path

from .views import AppointmentViewSet


urlpatterns = [
    path(
        "appointments/",
        AppointmentViewSet.as_view({"get": "list"}),
        name="list_appointments",
    ),
    path(
        "appointments/create/",
        AppointmentViewSet.as_view({"post": "create"}),
        name="create_appointment",
    ),
    path(
        "appointments/update/<int:pk>/",
        AppointmentViewSet.as_view({"put": "update", "patch": "partial_update"}),
        name="update_appointment",
    ),
    path(
        "appointments/detail/<int:pk>/",
        AppointmentViewSet.as_view({"get": "retrieve"}),
        name="detail_appointment",
    ),
]
