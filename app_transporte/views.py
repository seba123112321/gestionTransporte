from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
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


@login_required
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


class ConductorListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Conductor
    template_name = "app_transporte/conductor_list.html"
    context_object_name = "conductores"
    permission_required = "app_transporte.view_conductor"
    raise_exception = True


class ConductorDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Conductor
    template_name = "app_transporte/conductor_detail.html"
    context_object_name = "conductor"
    permission_required = "app_transporte.view_conductor"
    raise_exception = True


class ConductorCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Conductor
    form_class = ConductorForm
    template_name = "app_transporte/conductor_form.html"
    success_url = reverse_lazy("conductor_list")
    permission_required = "app_transporte.add_conductor"
    raise_exception = True


class ConductorUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Conductor
    form_class = ConductorForm
    template_name = "app_transporte/conductor_form.html"
    success_url = reverse_lazy("conductor_list")
    permission_required = "app_transporte.change_conductor"
    raise_exception = True


class ConductorDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Conductor
    template_name = "app_transporte/conductor_confirm_delete.html"
    context_object_name = "conductor"
    success_url = reverse_lazy("conductor_list")
    permission_required = "app_transporte.delete_conductor"
    raise_exception = True


# --- CRUD Web: Vehiculo ---


class VehiculoListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Vehiculo
    template_name = "app_transporte/vehiculo_list.html"
    context_object_name = "vehiculos"
    permission_required = "app_transporte.view_vehiculo"
    raise_exception = True


class VehiculoDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Vehiculo
    template_name = "app_transporte/vehiculo_detail.html"
    context_object_name = "vehiculo"
    permission_required = "app_transporte.view_vehiculo"
    raise_exception = True


class VehiculoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Vehiculo
    form_class = VehiculoForm
    template_name = "app_transporte/vehiculo_form.html"
    success_url = reverse_lazy("vehiculo_list")
    permission_required = "app_transporte.add_vehiculo"
    raise_exception = True


class VehiculoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Vehiculo
    form_class = VehiculoForm
    template_name = "app_transporte/vehiculo_form.html"
    success_url = reverse_lazy("vehiculo_list")
    permission_required = "app_transporte.change_vehiculo"
    raise_exception = True


class VehiculoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Vehiculo
    template_name = "app_transporte/vehiculo_confirm_delete.html"
    context_object_name = "vehiculo"
    success_url = reverse_lazy("vehiculo_list")
    permission_required = "app_transporte.delete_vehiculo"
    raise_exception = True


# --- CRUD Web: Ruta ---


class RutaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Ruta
    template_name = "app_transporte/ruta_list.html"
    context_object_name = "rutas"
    permission_required = "app_transporte.view_ruta"
    raise_exception = True


class RutaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Ruta
    template_name = "app_transporte/ruta_detail.html"
    context_object_name = "ruta"
    permission_required = "app_transporte.view_ruta"
    raise_exception = True


class RutaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Ruta
    form_class = RutaForm
    template_name = "app_transporte/ruta_form.html"
    success_url = reverse_lazy("ruta_list")
    permission_required = "app_transporte.add_ruta"
    raise_exception = True


class RutaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Ruta
    form_class = RutaForm
    template_name = "app_transporte/ruta_form.html"
    success_url = reverse_lazy("ruta_list")
    permission_required = "app_transporte.change_ruta"
    raise_exception = True


class RutaDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Ruta
    template_name = "app_transporte/ruta_confirm_delete.html"
    context_object_name = "ruta"
    success_url = reverse_lazy("ruta_list")
    permission_required = "app_transporte.delete_ruta"
    raise_exception = True


# --- CRUD Web: Viaje ---


class ViajeListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Viaje
    template_name = "app_transporte/viaje_list.html"
    context_object_name = "viajes"
    permission_required = "app_transporte.view_viaje"
    raise_exception = True


class ViajeDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Viaje
    template_name = "app_transporte/viaje_detail.html"
    context_object_name = "viaje"
    permission_required = "app_transporte.view_viaje"
    raise_exception = True


class ViajeCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Viaje
    form_class = ViajeForm
    template_name = "app_transporte/viaje_form.html"
    success_url = reverse_lazy("viaje_list")
    permission_required = "app_transporte.add_viaje"
    raise_exception = True


class ViajeUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Viaje
    form_class = ViajeForm
    template_name = "app_transporte/viaje_form.html"
    success_url = reverse_lazy("viaje_list")
    permission_required = "app_transporte.change_viaje"
    raise_exception = True


class ViajeDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Viaje
    template_name = "app_transporte/viaje_confirm_delete.html"
    context_object_name = "viaje"
    success_url = reverse_lazy("viaje_list")
    permission_required = "app_transporte.delete_viaje"
    raise_exception = True
