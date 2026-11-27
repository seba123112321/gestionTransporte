from django import forms
from .models import Conductor, Ruta, Vehiculo, Viaje


class ConductorForm(forms.ModelForm):
    class Meta:
        model = Conductor
        fields = ["nombre", "apellido", "rut", "licencia", "telefono", "activo"]
        widgets = {
            "nombre": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Sebastián",
                }
            ),
            "apellido": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Muñoz",
                }
            ),
            "rut": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: 18.234.567-8",
                }
            ),
            "licencia": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: A3 / A4 / B",
                }
            ),
            "telefono": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: +56 9 1234 5678",
                }
            ),
            "activo": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),
        }


class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = [
            "patente",
            "marca",
            "modelo",
            "anio",
            "capacidad",
            "estado",
            "conductor_asignado",
        ]
        widgets = {
            "patente": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: ABCD12",
                }
            ),
            "marca": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Mercedes-Benz",
                }
            ),
            "modelo": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Sprinter",
                }
            ),
            "anio": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1990,
                    "max": 2030,
                    "placeholder": "Ej: 2024",
                }
            ),
            "capacidad": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                    "placeholder": "Capacidad de pasajeros o carga",
                }
            ),
            "estado": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "conductor_asignado": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }


class RutaForm(forms.ModelForm):
    class Meta:
        model = Ruta
        fields = [
            "codigo",
            "origen",
            "destino",
            "distancia_km",
            "duracion_estimada_min",
            "activa",
        ]
        widgets = {
            "codigo": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: RUT-001",
                }
            ),
            "origen": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Temuco",
                }
            ),
            "destino": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Villarrica",
                }
            ),
            "distancia_km": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": "0.01",
                    "placeholder": "Ej: 85.50",
                }
            ),
            "duracion_estimada_min": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                    "placeholder": "Duración estimada en minutos",
                }
            ),
            "activa": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),
        }


class ViajeForm(forms.ModelForm):
    class Meta:
        model = Viaje
        fields = [
            "ruta",
            "vehiculo",
            "conductor",
            "fecha_salida",
            "fecha_llegada_estimada",
            "estado",
            "observaciones",
        ]
        widgets = {
            "ruta": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "vehiculo": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "conductor": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "fecha_salida": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local",
                }
            ),
            "fecha_llegada_estimada": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local",
                }
            ),
            "estado": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "observaciones": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Observaciones del viaje (opcional)",
                }
            ),
        }