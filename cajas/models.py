from django.db import models
from usuarios.models import Usuario


class EstadoCaja(models.Model):
    """Estados posibles de una caja (Abierta, Cerrada, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'ESTADO_CAJA'
        verbose_name = 'Estado de Caja'
        verbose_name_plural = 'Estados de Cajas'

    def __str__(self):
        return self.descripcion


class Caja(models.Model):
    """Modelo de Caja/Registrador"""
    id = models.BigAutoField(primary_key=True)
    nombre = models.CharField(max_length=255)

    class Meta:
        db_table = 'CAJA'
        verbose_name = 'Caja'
        verbose_name_plural = 'Cajas'

    def __str__(self):
        return self.nombre


class SesionCaja(models.Model):
    """Sesión de operación de una caja"""
    id = models.BigAutoField(primary_key=True)
    fechaApertura = models.DateTimeField(
        auto_now_add=True,
        db_column='fechaApertura'
    )
    fechaCierre = models.DateTimeField(
        null=True,
        blank=True,
        db_column='fechaCierre'
    )
    montoApertura = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='montoApertura'
    )
    montoAperturaSistema = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='montoAperturaSistema'
    )
    montoCierre = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        db_column='montoCierre'
    )
    montoCierreSistema = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        db_column='montoCierreSistema'
    )
    
    # Relaciones
    idUsuario = models.ForeignKey(
        Usuario,
        on_delete=models.RESTRICT,
        db_column='idUsuario'
    )
    idCaja = models.ForeignKey(
        Caja,
        on_delete=models.RESTRICT,
        db_column='idCaja'
    )
    idEstadoCaja = models.ForeignKey(
        EstadoCaja,
        on_delete=models.RESTRICT,
        db_column='idEstadoCaja'
    )

    class Meta:
        db_table = 'SESION_CAJA'
        verbose_name = 'Sesión de Caja'
        verbose_name_plural = 'Sesiones de Cajas'
        ordering = ['-fechaApertura']

    def __str__(self):
        return f"{self.idCaja.nombre} - {self.fechaApertura}"
