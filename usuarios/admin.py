from django.contrib import admin
from .models import EstadoUsuario, Usuario, Bitacora

admin.site.register(EstadoUsuario)
admin.site.register(Usuario)
admin.site.register(Bitacora)
