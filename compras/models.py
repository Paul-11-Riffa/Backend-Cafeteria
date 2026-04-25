from django.db import models
from django.core.validators import RegexValidator
from usuarios.models import Usuario
from inventario.models import Insumo


phone_validator = RegexValidator(
    regex=r'^\+?[0-9\s]{8,15}$',
    message='El número de teléfono debe tener entre 8 y 15 caracteres',
    code='invalid_phone'
)


class EstadoProveedor(models.Model):
    """Estados posibles de un proveedor (Activo, Inactivo, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'ESTADO_PROVEEDOR'
        verbose_name = 'Estado de Proveedor'
        verbose_name_plural = 'Estados de Proveedores'

    def __str__(self):
        return self.descripcion


class Proveedor(models.Model):
    """Modelo de Proveedor"""
    id = models.BigAutoField(primary_key=True)
    razonSocial = models.CharField(
        max_length=255,
        db_column='razonSocial'
    )
    nit = models.CharField(max_length=50, unique=True)
    nombreContacto = models.CharField(
        max_length=255,
        db_column='nombreContacto'
    )
    telefonocontacto = models.CharField(
        max_length=20,
        validators=[phone_validator],
        blank=True,
        db_column='telefonocontacto'
    )
    correoElectronico = models.EmailField(
        db_column='correoElectronico'
    )
    direccion = models.TextField()
    
    # Relaciones
    idEstadoProveedor = models.ForeignKey(
        EstadoProveedor,
        on_delete=models.RESTRICT,
        db_column='idEstadoProveedor'
    )

    class Meta:
        db_table = 'PROVEEDOR'
        verbose_name = 'Proveedor'
        verbose_name_plural = 'Proveedores'

    def __str__(self):
        return self.razonSocial


class EstadoCompra(models.Model):
    """Estados posibles de una compra (Pendiente, Completada, Cancelada, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'ESTADO_COMPRA'
        verbose_name = 'Estado de Compra'
        verbose_name_plural = 'Estados de Compras'

    def __str__(self):
        return self.descripcion


class Compra(models.Model):
    """Modelo de Compra/Orden de Compra"""
    id = models.BigAutoField(primary_key=True)
    nroFacturaProveedor = models.CharField(
        max_length=255,
        db_column='nroFacturaProveedor'
    )
    fechaCompra = models.DateTimeField(
        auto_now_add=True,
        db_column='fechaCompra'
    )
    totalCompra = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='totalCompra'
    )
    
    # Relaciones
    idUsuario = models.ForeignKey(
        Usuario,
        on_delete=models.RESTRICT,
        db_column='idUsuario'
    )
    idEstadoCompra = models.ForeignKey(
        EstadoCompra,
        on_delete=models.RESTRICT,
        db_column='idEstadoCompra'
    )
    idProveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.RESTRICT,
        db_column='idProveedor'
    )

    class Meta:
        db_table = 'COMPRA'
        verbose_name = 'Compra'
        verbose_name_plural = 'Compras'
        ordering = ['-fechaCompra']

    def __str__(self):
        return f"{self.nroFacturaProveedor} - {self.fechaCompra}"


class DetalleCompra(models.Model):
    """Detalle de items en una compra"""
    idCompra = models.ForeignKey(
        Compra,
        on_delete=models.RESTRICT,
        db_column='idCompra',
        primary_key=False
    )
    idInsumo = models.ForeignKey(
        Insumo,
        on_delete=models.RESTRICT,
        db_column='idInsumo',
        primary_key=False
    )
    cantidad = models.IntegerField()
    precioUnitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='precioUnitario'
    )
    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    class Meta:
        db_table = 'DETALLE_COMPRA'
        verbose_name = 'Detalle de Compra'
        verbose_name_plural = 'Detalles de Compras'
        unique_together = ('idCompra', 'idInsumo')

    def __str__(self):
        return f"{self.idInsumo.nombre} - {self.cantidad}"
