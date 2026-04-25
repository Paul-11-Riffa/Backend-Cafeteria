from django.contrib import admin
from .models import UnidadMedida, Insumo, TipoMovimiento, Inventario

admin.site.register(UnidadMedida)
admin.site.register(Insumo)
admin.site.register(TipoMovimiento)
admin.site.register(Inventario)
