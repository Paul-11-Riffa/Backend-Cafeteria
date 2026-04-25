from django.contrib import admin
from .models import TipoContrato, Turno, EstadoCivil, Nacionalidad, Rol, Empleado

admin.site.register(TipoContrato)
admin.site.register(Turno)
admin.site.register(EstadoCivil)
admin.site.register(Nacionalidad)
admin.site.register(Rol)
admin.site.register(Empleado)
