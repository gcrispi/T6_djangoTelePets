from django.shortcuts import render
from .models import Categoria, Servicio
# Create your views here.


def inicio(request):
    return render(request, "inicio.html")


def servicios(request):
    es_usuario = False
    servicios = Servicio.objects.all()
    # Validar si el usuario está autenticado y es Premium
    if request.user.is_authenticated:
        es_usuario = True
    return render(
        request, "servicios.html", {"servicios": servicios, "es_usuario": es_usuario}
    )


def contacto(request):
    categorias = Categoria.objects.all()
    servicios = Servicio.objects.all()

    if request.method == "POST":
        rut = request.POST.get("rut")
        nombre = request.POST.get("nombre")
        mensaje = request.POST.get("mensaje")
        categoria = request.POST.get("categoria")
        servicio = request.POST.get("servicio")
        print(
            f"Rut: {rut} - Nombre: {nombre} - Mensaje: {mensaje} - Categoria: {categoria} - Servicio: {servicio}"
        )

    return render(
        request, "contacto.html", {"servicios": servicios, "categorias": categorias}
    )


def quienes_somos(request):
    return render(request, "quienes.html")
