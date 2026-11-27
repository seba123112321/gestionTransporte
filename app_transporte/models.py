from django.db import models


class Conductor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    rut = models.CharField(max_length=12, unique=True)
    licencia = models.CharField(max_length=20)
    telefono = models.CharField(max_length=20, blank=True)
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["apellido", "nombre"]

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.rut})"


class Vehiculo(models.Model):
    class Estado(models.TextChoices):
        DISPONIBLE = "DISPONIBLE", "Disponible"
        EN_RUTA = "EN_RUTA", "En ruta"
        MANTENCION = "MANTENCION", "En mantención"

    patente = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=60)
    modelo = models.CharField(max_length=60)
    anio = models.PositiveIntegerField()
    capacidad = models.PositiveIntegerField(help_text="Capacidad de pasajeros o carga")
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.DISPONIBLE,
    )
    conductor_asignado = models.ForeignKey(
        Conductor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="vehiculos",
    )

    class Meta:
        ordering = ["patente"]

    def __str__(self):
        return f"{self.patente} - {self.marca} {self.modelo}"


class Ruta(models.Model):
    codigo = models.CharField(max_length=20, unique=True)
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    distancia_km = models.DecimalField(max_digits=7, decimal_places=2)
    duracion_estimada_min = models.PositiveIntegerField()
    activa = models.BooleanField(default=True)

    class Meta:
        ordering = ["codigo"]

    def __str__(self):
        return f"{self.codigo}: {self.origen} -> {self.destino}"


class Viaje(models.Model):
    class EstadoViaje(models.TextChoices):
        PROGRAMADO = "PROGRAMADO", "Programado"
        EN_CURSO = "EN_CURSO", "En curso"
        COMPLETADO = "COMPLETADO", "Completado"
        CANCELADO = "CANCELADO", "Cancelado"

    ruta = models.ForeignKey(Ruta, on_delete=models.PROTECT, related_name="viajes")
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.PROTECT, related_name="viajes")
    conductor = models.ForeignKey(Conductor, on_delete=models.PROTECT, related_name="viajes")
    fecha_salida = models.DateTimeField()
    fecha_llegada_estimada = models.DateTimeField()
    estado = models.CharField(
        max_length=20,
        choices=EstadoViaje.choices,
        default=EstadoViaje.PROGRAMADO,
    )
    observaciones = models.TextField(blank=True)

    class Meta:
        ordering = ["-fecha_salida"]

    def __str__(self):
        return f"Viaje #{self.id} ({self.ruta.codigo} - {self.get_estado_display()})"