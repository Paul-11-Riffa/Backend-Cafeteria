from django.db import models
from django.core.validators import URLValidator
from django.utils.translation import gettext_lazy as _


class EstadoUsuario(models.Model):
    """Estados posibles de un usuario (Activo, Inactivo, Bloqueado, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'ESTADO_USUARIO'
        verbose_name = 'Estado de Usuario'
        verbose_name_plural = 'Estados de Usuarios'

    def __str__(self):
        return self.descripcion


class Usuario(models.Model):
    """Modelo de Usuario del Sistema - Autenticación"""
    id = models.BigAutoField(primary_key=True)
    nombreUsuario = models.CharField(
        max_length=150,
        unique=True,
        db_column='nombreUsuario'
    )
    correoElectronico = models.EmailField(
        unique=True,
        db_column='correoElectronico'
    )
    fechaCreacion = models.DateTimeField(
        auto_now_add=True,
        db_column='fechaCreacion'
    )
    idEstadoUsuario = models.ForeignKey(
        EstadoUsuario,
        on_delete=models.RESTRICT,
        db_column='idEstadoUsuario'
    )
    
    # Campos adicionales para seguridad
    contrasena = models.CharField(max_length=255, blank=True)
    es_activo = models.BooleanField(default=True)
    es_staff = models.BooleanField(default=False)
    es_superusuario = models.BooleanField(default=False)

    class Meta:
        db_table = 'USUARIO'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return self.nombreUsuario


class Bitacora(models.Model):
    """Registro de auditoría de acceso al sistema"""
    id = models.BigAutoField(primary_key=True)
    fechaLogueo = models.DateTimeField(
        auto_now_add=True,
        db_column='fechaLogueo'
    )
    fechaLogout = models.DateTimeField(
        null=True,
        blank=True,
        db_column='fechaLogout'
    )
    ip = models.GenericIPAddressField(db_column='ip')
    idUsuario = models.ForeignKey(
        Usuario,
        on_delete=models.RESTRICT,
        db_column='idUsuario'
    )

    class Meta:
        db_table = 'BITACORA'
        verbose_name = 'Bitácora'
        verbose_name_plural = 'Bitácoras'
        ordering = ['-fechaLogueo']

    def __str__(self):
        return f"{self.idUsuario.nombreUsuario} - {self.fechaLogueo}"
