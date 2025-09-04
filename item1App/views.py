from django.shortcuts import render
from py_0 import py
from item1App.models import Producto
# Create your views here.

def index(request):
    return render(request, "item1App/inicio.html")

def num_view(request):
    data: dict = {}
    num: int = 1
    for ind in py.range(1,12):
        if ind % 2 == 0:
            data[ind] = 0
        else:
            data[ind] = num
            num *= 2
    return render(request, "item1App/despliegue.html", {"num_view": data})

def log_view(request):
    productos = Producto.objects.all()
    return render(request, "item1App/despliegue.html", {"log_view": productos})