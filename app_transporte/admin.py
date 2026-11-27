from django.contrib import admin
from .models import Conductor, Ruta, Vehiculo, Viaje


@admin.register(Conductor)
class ConductorAdmin(admin.ModelAdmin):
    list_display = ("id", "rut", "nombre", "apellido", "licencia", "activo")
    search_fields = ("rut", "nombre", "apellido")
    list_filter = ("activo",)


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ("id", "patente", "marca", "modelo", "anio", "capacidad", "estado", "conductor_asignado")
    search_fields = ("patente", "marca", "modelo")
    list_filter = ("estado", "marca")


@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):
    list_display = ("id", "codigo", "origen", "destino", "distancia_km", "duracion_estimada_min", "activa")
    search_fields = ("codigo", "origen", "destino")
    list_filter = ("activa",)


@admin.register(Viaje)
class ViajeAdmin(admin.ModelAdmin):
    list_display = ("id", "ruta", "vehiculo", "conductor", "fecha_salida", "estado")
    list_filter = ("estado", "ruta")