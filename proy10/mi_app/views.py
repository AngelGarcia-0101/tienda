import json

from django.http import JsonResponse
from django.shortcuts import render, redirect

from .models import Producto
from django.shortcuts import get_object_or_404

from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods


# Guarda un nuevo producto (POST para crear, Get para presentar formulario)
def producto_create(request):
    if request.method == 'GET':
        return render(request, 'mi_app/producto_form.html')
    else:
        nombre = request.POST.get('nombre')
        precio = float(request.POST.get('precio'))
        cantidad = int(request.POST.get('cantidad'))

        Producto.objects.create(nombre=nombre, precio=precio, cantidad=cantidad)
        return redirect('/productos')

# Muestra registros (GET)
def productos_list(request):
    productos = Producto.objects.all()
    return render(request, 'mi_app/productos.html', {'productos': productos, 'mensaje': 'Hola desde Django',})

def productos_update(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        producto.nombre = request.POST.get('nombre')
        producto.precio = float(request.POST.get('precio'))
        producto.cantidad = int(request.POST.get('cantidad'))
        producto.save()
        return redirect('/productos')

    return render(request, 'mi_app/producto_form.html', {'producto': producto})

def productos_delete(request, id):
    producto = get_object_or_404(Producto, pk=id)

    if request.method == 'POST':
        producto.delete()
        return redirect('productos_list')  # Usa el nombre de la ruta, no la URL directa

    return render(request, 'mi_app/producto_confirm_delete.html', {'producto': producto})

'''
API REST
'''

@csrf_exempt
@require_http_methods(["GET","POST"])
def productos_api(request):
    if request.method == "GET":
        productos = list(Producto.objects.values())
        return JsonResponse(productos,safe=False)
    elif request.method == "POST":
        body = json.loads(request.body)
        producto = Producto.objects.create(
            nombre=body["nombre"],
            cantidad=int(body["cantidad"]),
            precio=float(body["precio"]),
        )
        return JsonResponse({"id":producto.id,"message":"Producto creado"},status=201)

@csrf_exempt
@require_http_methods(["GET", "PUT","DELETE"])
def producto_api(request, id):
    try:
        producto = Producto.objects.get(pk=id)
    except Producto.DoesNotExist:
        return JsonResponse({"error":"No encontrado"},status=404)
    if request.method == "GET":
        return JsonResponse({
            "id":producto.id,
            "nombre":producto.nombre,
            "cantidad": producto.cantidad,
            "precio":producto.precio

        })
    elif request.method == "PUT":
        body = json.loads(request.body)
        producto.nombre = body.get("nombre",producto.nombre)
        producto.cantidad =int(body.get("cantidad",producto.cantidad))
        producto.precio = float(body.get("precio", producto.precio))
        producto.save()
        return JsonResponse({"id":producto.id,"message":"Producto actualizado"})
    elif request.method == "DELETE":
        producto.delete()
        return JsonResponse({"message":"Producto eliminado"})





















