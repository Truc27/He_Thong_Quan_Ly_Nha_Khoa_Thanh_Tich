from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("accounts/", include("accounts.urls")),
    path("patients/", include("patients.urls")),
    path("clinic/", include("clinic.urls")),
    path("appointments/", include("appointments.urls")),
    path("examinations/", include("examinations.urls")),
    path("billing/", include("billing.urls")),
    path("reports/", include("reports.urls")),
]
