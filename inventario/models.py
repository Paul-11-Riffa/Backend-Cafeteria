from django.db import models
from usuarios.models import Usuario


class UnidadMedida(models.Model):
    """Unidades de medida para insumos (kg, L, unidad, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.CharField(max_length=100)

    class Meta:
        db_table = 'UNIDAD_MEDIDA'
        verbose_name = 'Unidad de Medida'
        verbose_name_plural = 'Unidades de Medida'

    def __str__(self):
        return self.descripcion


class Insumo(models.Model):
    """Modelo de Insumo/Ingrediente"""
    id = models.BigAutoField(primary_key=True)
    nombre = models.CharField(max_length=255)
    stockActual = models.IntegerField(
        default=0,
        db_column='stockActual'
    )
    stockMinimo = models.IntegerField(
        default=0,
        db_column='stockMinimo'
    )
    
    # Relaciones
    idUnidadMedida = models.ForeignKey(
        UnidadMedida,
        on_delete=models.RESTRICT,
        db_column='idUnidadMedida'
    )

    class Meta:
        db_table = 'INSUMO'
        verbose_name = 'Insumo'
        verbose_name_plural = 'Insumos'

    def __str__(self):
        return self.nombre


class TipoMovimiento(models.Model):
    """Tipos de movimiento de inventario (Entrada, Salida, Ajuste, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.CharField(max_length=100)

    class Meta:
        db_table = 'TIPO_MOVIMIENTO'
        verbose_name = 'Tipo de Movimiento'
        verbose_name_plural = 'Tipos de Movimientos'

    def __str__(self):
        return self.descripcion


class Inventario(models.Model):
    """Registro de movimientos de inventario"""
    id = models.BigAutoField(primary_key=True)
    cantidad = models.IntegerField()
    fechaMovimiento = models.DateTimeField(
        auto_now_add=True,
        db_column='fechaMovimiento'
    )
    
    # Relaciones
    idUsuario = models.ForeignKey(
        Usuario,
        on_delete=models.RESTRICT,
        db_column='idUsuario'
    )
    idInsumo = models.ForeignKey(
        Insumo,
        on_delete=models.RESTRICT,
        db_column='idInsumo'
    )

    class Meta:
        db_table = 'INVENTARIO'
        verbose_name = 'Movimiento de Inventario'
        verbose_name_plural = 'Movimientos de Inventario'
        ordering = ['-fechaMovimiento']

    def __str__(self):
        return f"{self.idInsumo.nombre} - {self.cantidad}"
