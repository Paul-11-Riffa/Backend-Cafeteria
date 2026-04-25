from django.db import models
from django.core.validators import RegexValidator
from usuarios.models import Usuario


phone_validator = RegexValidator(
    regex=r'^\+?[0-9\s]{8,15}$',
    message='El número de teléfono debe tener entre 8 y 15 caracteres',
    code='invalid_phone'
)


class Cliente(models.Model):
    """Modelo de Cliente del Sistema"""
    id = models.BigAutoField(primary_key=True)
    nombre = models.CharField(max_length=255)
    apellido = models.CharField(max_length=255)
    correoElectronico = models.EmailField(
        unique=True,
        db_column='correoElectronico'
    )
    celular = models.CharField(
        max_length=20,
        validators=[phone_validator],
        blank=True
    )
    telefono = models.CharField(
        max_length=20,
        validators=[phone_validator],
        blank=True
    )
    fechaNacimiento = models.DateField(
        null=True,
        blank=True,
        db_column='fechaNacimiento'
    )
    puntosAcumulados = models.IntegerField(
        default=0,
        db_column='puntosAcumulados'
    )
    
    # Relaciones
    idUsuario = models.ForeignKey(
        Usuario,
        on_delete=models.RESTRICT,
        db_column='idUsuario'
    )

    class Meta:
        db_table = 'CLIENTE'
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
