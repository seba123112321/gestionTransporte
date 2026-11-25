from django.urls import path
from . import views

urlpatterns = [
    path("", views.bienvenida, name="bienvenida"),
    path("test-404/", views.error_404_personalizado, {"exception": Exception("prueba")}, name="test_404"),
]