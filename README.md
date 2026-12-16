# Gestión de Transporte (`gestionTransporte`)

Aplicación web y API REST desarrollada en Python y Django con persistencia en MySQL e interfaz CRUD mediante CBV, `ModelForm` y Bootstrap para la gestión de conductores, vehículos, rutas y viajes.

## Preparación del Entorno y Dependencias

1. Clonar el Repositorio
     ```bash
     git clone [https://github.com/seba123112321/gestionTransporte.git](https://github.com/seba123112321/gestionTransporte.git)
     cd gestionTransporte
     ```

2. Creación y Activación del Ambiente Virtual
   - Creamos un ambiente virtual (`.venv`) para aislar las librerías del proyecto:

     ```bash
     python -m venv .venv
     ```

   - Activamos el entorno según la consola que estemos usando en Windows:

     ```powershell
     # PowerShell:
     .\.venv\Scripts\Activate.ps1
     ```

     ```cmd
     # CMD:
     .venv\Scripts\activate.bat
     ```

   - Si PowerShell bloquea la ejecución de scripts por política de seguridad, habilitamos el permiso para el proceso actual:

     ```powershell
     Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
     ```

3. Instalación de Dependencias
   - Con `.venv` activo, instalamos las librerías del proyecto (o desde `requirements.txt`):

     ```bash
     pip install -r requirements.txt
     ```

   - Las dependencias principales utilizadas son:
     - `django`: framework web principal (versión 6.1.3).
     - `djangorestframework`: herramientas para construir la API REST y serializadores.
     - `mysqlclient`: conector de Python hacia MySQL.
     - `python-dotenv`: lectura de variables de entorno desde `.env`.

---

 Evaluación 1 

1. Scripts SQL y Usuario de Base de Datos

     ```powershell
     & "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p < sql\bd.sql
     & "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p < sql\usuarios.sql
     & "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p < sql\permisos.sql
     ```

2. Desacoplar Credenciales con `.env`
   - Para no dejar datos sensibles ni credenciales de base de datos hardcodeadas en el código, creamos el archivo `.env` en la raíz del proyecto (junto a `manage.py`) y lo incluimos en `.gitignore`.
   - En `config/settings.py` configuramos `DATABASES` con el motor `'django.db.backends.mysql'` leyendo las variables de entorno.

3. Definición de Modelos y Migraciones
   - En `app_transporte/models.py` definimos las clases del dominio heredando de `models.Model`:
     - `Conductor`: datos del conductor, RUT único, licencia, teléfono y estado.
     - `Vehiculo`: patente única, marca, modelo, año, capacidad, estado y relación opcional con `Conductor`.
     - `Ruta`: código único, origen, destino, distancia, duración estimada y estado.
     - `Viaje`: relación con `Ruta`, `Vehiculo` y `Conductor`, fechas de salida/llegada, estado y observaciones.
   - Verificamos el proyecto y aplicamos las migraciones a MySQL:

     ```bash
     python manage.py check
     python manage.py makemigrations
     python manage.py migrate
     ```

   - Para consultar rápidamente los datos guardados en las tablas desde consola, podemos abrir la shell de Django:

     ```bash
     python manage.py shell
     ```

     ```python
     list(Conductor.objects.values())
     list(Vehiculo.objects.values())
     list(Ruta.objects.values())
     list(Viaje.objects.values())
     exit()
     ```

---



Evaluación 2 

1. Serializadores (`serializers.py`)
   - Creamos `app_transporte/serializers.py` usando `serializers.ModelSerializer` para convertir los modelos `Conductor`, `Vehiculo`, `Ruta` y `Viaje` a formato JSON.

2. Vistas `ModelViewSet` y Rutas con `DefaultRouter`
   - En `app_transporte/views.py` definimos los `ModelViewSet` asociados a cada modelo y su serializador.
   - En `app_transporte/urls.py` registramos los recursos con `routers.DefaultRouter()` y en `config/urls.py` incluimos las rutas bajo el prefijo `api/`.

3. Probar la API REST en el Navegador
   - Iniciamos el servidor de desarrollo:

     ```bash
     python manage.py runserver
     ```

   - Abrimos `http://127.0.0.1:8000/api/` en el navegador para ver la raíz de la API y los enlaces a `/api/conductores/`, `/api/vehiculos/`, `/api/rutas/` y `/api/viajes/`.
   - En cada vista podemos usar los botones de la interfaz navegable:
     - GET: consultar el listado de registros o un registro específico en JSON.
     - OPTIONS: inspeccionar los métodos HTTP permitidos y los campos/metadatos del endpoint.

---

 Evaluación 3 
1. Formularios con `ModelForm` (`forms.py`)
   - En `app_transporte/forms.py` creamos los formularios heredando de `forms.ModelForm` para cada entidad, asignando clases y widgets de Bootstrap (`form-control`, `form-select`, etc.).

2. Vistas Basadas en Clases (`views.py`) y Rutas Web (`urls.py`)
   - Implementamos las vistas genéricas basadas en clases para cada modelo:
     - `ListView`: muestra el listado de registros.
     - `DetailView`: muestra el detalle de un registro por `pk`.
     - `CreateView`: muestra y guarda el formulario de creación (`success_url` con `reverse_lazy`).
     - `UpdateView`: carga el registro por `pk` y guarda las modificaciones.
     - `DeleteView`: solicita confirmación previa y elimina el registro.
   - También configuramos la vista pública de bienvenida (`/`), la plantilla base (`base.html`) con barra de navegación hacia Inicio, Conductores, Vehículos, Rutas, Viajes y API REST, y la plantilla `404.html`.
   - Recordar ubicar las plantillas de cada app en `app_transporte/templates/app_transporte/` para que Django las resuelva sin `TemplateDoesNotExist`.

3. Pruebas de funcionamiento 
   - Con `python manage.py runserver` corriendo, entramos a `http://127.0.0.1:8000/` y navegamos por los módulos.
   - Probamos crear, listar, ver detalle, editar y eliminar en este orden para respetar relaciones entre entidades:
   `/conductores/`
   `/rutas/`
   `/vehiculos/`
   `/viajes/`
 

  Evaluacion 4 
 Librerías instaladas

`drf-yasg`: para la generacion automatica de documentación OpenAPI, Swagger UI y ReDoc para Django REST Framework.
`python-dotenv`: para la lectura de variables de entorno desde el archivo `.env` en `config/settings.py`.

bash
pip install drf-yasg python-dotenv

Para poder mantener las librerias actualizadas y estandarizadas para todo el equipo de desarrollo, crearemos un archivo de requerimientos con el siguiente comando:
`pip freeze > requirements.txt`

//////////////////////////////////////////7
` Clave base de datos` 
root123
////////////////////////////////

//// DATOS SUPER USUARIO /////////////////////////////
Nombre de usuario (leave blank to use 'sebas'): admin
 Dirección de correo electrónico: user@admin.cl
 Password: admin123

 GRUPOS 
 - Consultas
 - Operadores

 usuarios 
 manuel 
 ContrasenaPrueba123 


***************** 
# GRUPOSS

from django.contrib.auth.models import Group, Permission

modelos = ["conductor", "vehiculo", "ruta", "viaje"]

# 1. SoloLectura: solo ver (view_*)
solo_lectura, _ = Group.objects.get_or_create(name="SoloLectura")
solo_lectura.permissions.set(
    Permission.objects.filter(
        content_type__app_label="app_transporte",
        codename__in=[f"view_{m}" for m in modelos],
    )
)

# 2. Operador: ver, crear y editar (sin borrar)
operador, _ = Group.objects.get_or_create(name="Operador")
operador.permissions.set(
    Permission.objects.filter(
        content_type__app_label="app_transporte",
        codename__in=[
            *(f"view_{m}" for m in modelos),
            *(f"add_{m}" for m in modelos),
            *(f"change_{m}" for m in modelos),
        ],
    )
)

# 3. Supervisor: ver, crear, editar y borrar en app_transporte
supervisor, _ = Group.objects.get_or_create(name="Supervisor")
supervisor.permissions.set(
    Permission.objects.filter(
        content_type__app_label="app_transporte",
        codename__in=[
            *(f"view_{m}" for m in modelos),
            *(f"add_{m}" for m in modelos),
            *(f"change_{m}" for m in modelos),
            *(f"delete_{m}" for m in modelos),
        ],
    )
)

print("Grupos actuales:", list(Group.objects.values_list("id", "name")))
