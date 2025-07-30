from django.urls import path
from . import views
urlpatterns = [
    path("", views.index, name="index"),
    path("Juan", views.Juan, name="Juan"),
    path("Vane", views.Vane, name="Vane"),
    path("Igna", views.Ignacio, name="Igna"),
    path("Aldy", views.Aldy, name="Aldy")
]