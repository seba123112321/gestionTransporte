from rest_framework import serializers
from .models import Conductor, Ruta, Vehiculo, Viaje


class ConductorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conductor
        fields = "__all__"


class VehiculoSerializer(serializers.ModelSerializer):
    conductor_nombre = serializers.StringRelatedField(source="conductor_asignado", read_only=True)

    class Meta:
        model = Vehiculo
        fields = "__all__"


class RutaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ruta
        fields = "__all__"


class ViajeSerializer(serializers.ModelSerializer):
    ruta_detalle = serializers.StringRelatedField(source="ruta", read_only=True)
    vehiculo_detalle = serializers.StringRelatedField(source="vehiculo", read_only=True)
    conductor_detalle = serializers.StringRelatedField(source="conductor", read_only=True)

    class Meta:
        model = Viaje
        fields = "__all__"