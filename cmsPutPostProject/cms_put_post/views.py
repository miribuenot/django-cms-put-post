from sys import exception

from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.template import loader
from django.views.decorators.csrf import csrf_exempt
from .models import Contenido


def favicon(request):
    img = open('cms_put_post/static/favicon.png', "rb")
    ans = img.read()
    img.close()
    return HttpResponse(ans, content_type="image/png")

def manage_petition(request, llave):
    if request.method == "POST":
        return manage_post(request, llave)
    elif request.method == "GET":
        return manage_get(request, llave)
    elif request.method == "PUT":
        return manage_put(request, llave)
    else:
        return render(request, "cms_put_post/NotAllowed.html")


def manage_post(request, llave):
    valor = request.POST['contenido']
    try:
        obj = Contenido.objects.get(clave=llave)
        obj.valor = valor
        obj.save()
    except Contenido.DoesNotExist:
        Contenido.objects.create(clave=llave, valor=valor)
    return manage_get(request, llave)

def manage_get(request, llave):
    try:
        body = Contenido.objects.get(clave=llave).valor
    except Contenido.DoesNotExist:
        body = "No se ha encontrado el contenido"
    print(loader.get_template("cms_put_post/Page.html").render({"body": body}, request))
    return render(request, "cms_put_post/Page.html",{"body": body})

def manage_put(request, llave):
    valor = request.body.decode('utf-8')
    try:
        obj = Contenido.objects.get(clave=llave)
        obj.valor = valor
        obj.save()
    except Contenido.DoesNotExist:
        Contenido.objects.create(clave=llave, valor=valor)
    return manage_get(request, llave)