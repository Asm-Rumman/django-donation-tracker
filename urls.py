from django.urls import path

from . import views

app_name = "donations"

urlpatterns = [
    path("", views.report, name="report"),
    path("export.csv", views.export_csv, name="export"),
]
