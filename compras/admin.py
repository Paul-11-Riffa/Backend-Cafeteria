from django.contrib import admin
from .models import EstadoProveedor, Proveedor, EstadoCompra, Compra, DetalleCompra

admin.site.register(EstadoProveedor)
admin.site.register(Proveedor)
admin.site.register(EstadoCompra)
admin.site.register(Compra)
admin.site.register(DetalleCompra)
