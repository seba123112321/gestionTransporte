from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)
from rest_framework import viewsets

from .forms import ConductorForm, RutaForm, VehiculoForm, ViajeForm
from .models import Conductor, Ruta, Vehiculo, Viaje
from .serializers import (
    ConductorSerializer,
    RutaSerializer,
    VehiculoSerializer,
    ViajeSerializer,
)


def bienvenida(request):
    nombre_sistema = "Sistema de Gestión de Transporte"
    descripcion = (
        "Plataforma web y API REST para gestionar conductores, vehículos, rutas "
        "y viajes con persistencia en MySQL y navegación entre módulos."
    )
    alcance_base = [
        "Gestión de conductores y licencias",
        "Control de flota vehicular y estados",
        "Administración de rutas y programación de viajes",
    ]
    contexto = {
        "nombre_sistema": nombre_sistema,
        "descripcion": descripcion,
        "alcance_base": alcance_base,
    }
    return render(request, "bienvenida.html", contexto)


def error_404_personalizado(request, exception):
    contexto = {
        "nombre_sistema": "Sistema de Gestión de Transporte",
        "ruta_solicitada": request.path,
        "mensaje": "La ruta solicitada no existe o no está disponible en el sistema.",
    }
    return render(request, "404.html", contexto, status=404)


# --- API REST (DRF) ---


class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer


class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer


class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer


class ViajeViewSet(viewsets.ModelViewSet):
    queryset = Viaje.objects.all()
    serializer_class = ViajeSerializer


# --- CRUD Web: Conductor ---


class ConductorListView(ListView):
    model = Conductor
    template_name = "app_transporte/conductor_list.html"
    context_object_name = "conductores"


class ConductorDetailView(DetailView):
    model = Conductor
    template_name = "app_transporte/conductor_detail.html"
    context_object_name = "conductor"


class ConductorCreateView(CreateView):
    model = Conductor
    form_class = ConductorForm
    template_name = "app_transporte/conductor_form.html"
    success_url = reverse_lazy("conductor_list")


class ConductorUpdateView(UpdateView):
    model = Conductor
    form_class = ConductorForm
    template_name = "app_transporte/conductor_form.html"
    success_url = reverse_lazy("conductor_list")


class ConductorDeleteView(DeleteView):
    model = Conductor
    template_name = "app_transporte/conductor_confirm_delete.html"
    context_object_name = "conductor"
    success_url = reverse_lazy("conductor_list")


# --- CRUD Web: Vehiculo ---


class VehiculoListView(ListView):
    model = Vehiculo
    template_name = "app_transporte/vehiculo_list.html"
    context_object_name = "vehiculos"


class VehiculoDetailView(DetailView):
    model = Vehiculo
    template_name = "app_transporte/vehiculo_detail.html"
    context_object_name = "vehiculo"


class VehiculoCreateView(CreateView):
    model = Vehiculo
    form_class = VehiculoForm
    template_name = "app_transporte/vehiculo_form.html"
    success_url = reverse_lazy("vehiculo_list")


class VehiculoUpdateView(UpdateView):
    model = Vehiculo
    form_class = VehiculoForm
    template_name = "app_transporte/vehiculo_form.html"
    success_url = reverse_lazy("vehiculo_list")


class VehiculoDeleteView(DeleteView):
    model = Vehiculo
    template_name = "app_transporte/vehiculo_confirm_delete.html"
    context_object_name = "vehiculo"
    success_url = reverse_lazy("vehiculo_list")


# --- CRUD Web: Ruta ---


class RutaListView(ListView):
    model = Ruta
    template_name = "app_transporte/ruta_list.html"
    context_object_name = "rutas"


class RutaDetailView(DetailView):
    model = Ruta
    template_name = "app_transporte/ruta_detail.html"
    context_object_name = "ruta"


class RutaCreateView(CreateView):
    model = Ruta
    form_class = RutaForm
    template_name = "app_transporte/ruta_form.html"
    success_url = reverse_lazy("ruta_list")


class RutaUpdateView(UpdateView):
    model = Ruta
    form_class = RutaForm
    template_name = "app_transporte/ruta_form.html"
    success_url = reverse_lazy("ruta_list")


class RutaDeleteView(DeleteView):
    model = Ruta
    template_name = "app_transporte/ruta_confirm_delete.html"
    context_object_name = "ruta"
    success_url = reverse_lazy("ruta_list")


# --- CRUD Web: Viaje ---


class ViajeListView(ListView):
    model = Viaje
    template_name = "app_transporte/viaje_list.html"
    context_object_name = "viajes"


class ViajeDetailView(DetailView):
    model = Viaje
    template_name = "app_transporte/viaje_detail.html"
    context_object_name = "viaje"


class ViajeCreateView(CreateView):
    model = Viaje
    form_class = ViajeForm
    template_name = "app_transporte/viaje_form.html"
    success_url = reverse_lazy("viaje_list")


class ViajeUpdateView(UpdateView):
    model = Viaje
    form_class = ViajeForm
    template_name = "app_transporte/viaje_form.html"
    success_url = reverse_lazy("viaje_list")


class ViajeDeleteView(DeleteView):
    model = Viaje
    template_name = "app_transporte/viaje_confirm_delete.html"
    context_object_name = "viaje"
    success_url = reverse_lazy("viaje_list")