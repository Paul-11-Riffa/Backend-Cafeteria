from django.db import models
from django.core.validators import RegexValidator


class TipoContrato(models.Model):
    """Tipos de contrato disponibles"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'TIPO_CONTRATO'
        verbose_name = 'Tipo de Contrato'
        verbose_name_plural = 'Tipos de Contratos'

    def __str__(self):
        return self.descripcion


class Turno(models.Model):
    """Turnos de trabajo disponibles"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'TURNO'
        verbose_name = 'Turno'
        verbose_name_plural = 'Turnos'

    def __str__(self):
        return self.descripcion


class EstadoCivil(models.Model):
    """Estados civiles disponibles"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'ESTADO_CIVIL'
        verbose_name = 'Estado Civil'
        verbose_name_plural = 'Estados Civiles'

    def __str__(self):
        return self.descripcion


class Nacionalidad(models.Model):
    """Nacionalidades disponibles"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'NACIONALIDAD'
        verbose_name = 'Nacionalidad'
        verbose_name_plural = 'Nacionalidades'

    def __str__(self):
        return self.descripcion


class Rol(models.Model):
    """Roles o cargos disponibles"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'ROL'
        verbose_name = 'Rol'
        verbose_name_plural = 'Roles'

    def __str__(self):
        return self.descripcion


# Validador para teléfono
phone_validator = RegexValidator(
    regex=r'^\+?[0-9\s]{8,15}$',
    message='El número de teléfono debe tener entre 8 y 15 caracteres',
    code='invalid_phone'
)


class Empleado(models.Model):
    """Modelo de Empleado"""
    id = models.BigAutoField(primary_key=True)
    nombre = models.CharField(max_length=255)
    apellido = models.CharField(max_length=255)
    numeroCarnetIdentidad = models.CharField(
        max_length=50,
        unique=True,
        db_column='numeroCarnetIdentidad'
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
    telefonoContacto = models.CharField(
        max_length=20,
        validators=[phone_validator],
        db_column='telefonoContacto'
    )
    nombreContacto = models.CharField(
        max_length=255,
        db_column='nombreContacto'
    )
    email = models.EmailField()
    direccion = models.TextField()
    salarioAcutal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='salarioAcutal'
    )
    
    # Relaciones
    idTipoContrato = models.ForeignKey(
        TipoContrato,
        on_delete=models.RESTRICT,
        db_column='idTipoContrato'
    )
    idTurno = models.ForeignKey(
        Turno,
        on_delete=models.RESTRICT,
        db_column='idTurno'
    )
    idEstadoCivil = models.ForeignKey(
        EstadoCivil,
        on_delete=models.RESTRICT,
        db_column='idEstadoCivil'
    )
    idNacionalidad = models.ForeignKey(
        Nacionalidad,
        on_delete=models.RESTRICT,
        db_column='idNacionalidad'
    )
    idRol = models.ForeignKey(
        Rol,
        on_delete=models.RESTRICT,
        db_column='idRol'
    )

    class Meta:
        db_table = 'EMPLEADO'
        verbose_name = 'Empleado'
        verbose_name_plural = 'Empleados'

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
