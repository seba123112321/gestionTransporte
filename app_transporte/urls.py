from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ConductorCreateView,
    ConductorDeleteView,
    ConductorDetailView,
    ConductorListView,
    ConductorUpdateView,
    ConductorViewSet,
    RutaCreateView,
    RutaDeleteView,
    RutaDetailView,
    RutaListView,
    RutaUpdateView,
    RutaViewSet,
    VehiculoCreateView,
    VehiculoDeleteView,
    VehiculoDetailView,
    VehiculoListView,
    VehiculoUpdateView,
    VehiculoViewSet,
    ViajeCreateView,
    ViajeDeleteView,
    ViajeDetailView,
    ViajeListView,
    ViajeUpdateView,
    ViajeViewSet,
    bienvenida,
)

router = DefaultRouter()
router.register(r"conductores", ConductorViewSet, basename="conductor")
router.register(r"vehiculos", VehiculoViewSet, basename="vehiculo")
router.register(r"rutas", RutaViewSet, basename="ruta")
router.register(r"viajes", ViajeViewSet, basename="viaje")

urlpatterns = [
    path("", bienvenida, name="bienvenida"),
    path("api/", include(router.urls)),
   
    # Conductores
    path("conductores/", ConductorListView.as_view(), name="conductor_list"),
    path("conductores/nuevo/", ConductorCreateView.as_view(), name="conductor_create"),
    path("conductores/<int:pk>/", ConductorDetailView.as_view(), name="conductor_detail"),
    path("conductores/<int:pk>/editar/", ConductorUpdateView.as_view(), name="conductor_update"),
    path("conductores/<int:pk>/eliminar/", ConductorDeleteView.as_view(), name="conductor_delete"),
   
    # Vehículos
    path("vehiculos/", VehiculoListView.as_view(), name="vehiculo_list"),
    path("vehiculos/nuevo/", VehiculoCreateView.as_view(), name="vehiculo_create"),
    path("vehiculos/<int:pk>/", VehiculoDetailView.as_view(), name="vehiculo_detail"),
    path("vehiculos/<int:pk>/editar/", VehiculoUpdateView.as_view(), name="vehiculo_update"),
    path("vehiculos/<int:pk>/eliminar/", VehiculoDeleteView.as_view(), name="vehiculo_delete"),
   
    # Rutas
    path("rutas/", RutaListView.as_view(), name="ruta_list"),
    path("rutas/nueva/", RutaCreateView.as_view(), name="ruta_create"),
    path("rutas/<int:pk>/", RutaDetailView.as_view(), name="ruta_detail"),
    path("rutas/<int:pk>/editar/", RutaUpdateView.as_view(), name="ruta_update"),
    path("rutas/<int:pk>/eliminar/", RutaDeleteView.as_view(), name="ruta_delete"),
   
    # Viajes
    path("viajes/", ViajeListView.as_view(), name="viaje_list"),
    path("viajes/nuevo/", ViajeCreateView.as_view(), name="viaje_create"),
    path("viajes/<int:pk>/", ViajeDetailView.as_view(), name="viaje_detail"),
    path("viajes/<int:pk>/editar/", ViajeUpdateView.as_view(), name="viaje_update"),
    path("viajes/<int:pk>/eliminar/", ViajeDeleteView.as_view(), name="viaje_delete"),
]