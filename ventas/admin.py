from django.contrib import admin
from .models import (
	EstadoVenta,
	OrigenVenta,
	Venta,
	MetodoPago,
	PagoVenta,
	TipoEntrega,
	Categoria,
	EstadoProducto,
	Producto,
	DetalleVenta,
	Factura,
	Receta,
)

admin.site.register(EstadoVenta)
admin.site.register(OrigenVenta)
admin.site.register(Venta)
admin.site.register(MetodoPago)
admin.site.register(PagoVenta)
admin.site.register(TipoEntrega)
admin.site.register(Categoria)
admin.site.register(EstadoProducto)
admin.site.register(Producto)
admin.site.register(DetalleVenta)
admin.site.register(Factura)
admin.site.register(Receta)
