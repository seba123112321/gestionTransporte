from django.shortcuts import render


def bienvenida(request):
    nombre_sistema = "Sistema de Gestión de Transporte"
    subtitulo = "Evaluación 1 · Base técnica en Python y Django"
    descripcion = (
        "Plataforma inicial orientada a centralizar la gestión de rutas, viajes, "
        "conductores y vehículos, sentando las bases para el historial operativo, "
        "la auditoría de estados y los indicadores de gestión."
    )
    alcance_base = [
        "Rutas y programación de viajes",
        "Control de flota (vehículos y conductores)",
        "Registro histórico de cambios de estado e indicadores",
    ]

    contexto = {
        "nombre_sistema": nombre_sistema,
        "subtitulo": subtitulo,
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