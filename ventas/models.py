from django.db import models
from usuarios.models import Usuario
from clientes.models import Cliente
from cajas.models import SesionCaja
from inventario.models import Insumo


class EstadoVenta(models.Model):
    """Estados posibles de una venta (Completada, Cancelada, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'ESTADO_VENTA'
        verbose_name = 'Estado de Venta'
        verbose_name_plural = 'Estados de Ventas'

    def __str__(self):
        return self.descripcion


class OrigenVenta(models.Model):
    """Origen de la venta (Mostrador, Delivery, Mesa, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'ORIGEN_VENTA'
        verbose_name = 'Origen de Venta'
        verbose_name_plural = 'Orígenes de Venta'

    def __str__(self):
        return self.descripcion


class Venta(models.Model):
    """Modelo de Venta"""
    id = models.BigAutoField(primary_key=True)
    fecha = models.DateTimeField(
        auto_now_add=True
    )
    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    descuento = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )
    totalFinal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='totalFinal'
    )
    
    # Relaciones
    idEstadoVenta = models.ForeignKey(
        EstadoVenta,
        on_delete=models.RESTRICT,
        db_column='idEstadoVenta'
    )
    idCliente = models.ForeignKey(
        Cliente,
        on_delete=models.RESTRICT,
        db_column='idCliente'
    )
    idUsuario = models.ForeignKey(
        Usuario,
        on_delete=models.RESTRICT,
        db_column='idUsuario'
    )
    idSesionCaja = models.ForeignKey(
        SesionCaja,
        on_delete=models.RESTRICT,
        db_column='idSesionCaja'
    )
    idOrigenVenta = models.ForeignKey(
        OrigenVenta,
        on_delete=models.RESTRICT,
        db_column='idOrigenVenta'
    )

    class Meta:
        db_table = 'VENTA'
        verbose_name = 'Venta'
        verbose_name_plural = 'Ventas'
        ordering = ['-fecha']

    def __str__(self):
        return f"Venta #{self.id} - {self.fecha}"


class MetodoPago(models.Model):
    """Métodos de pago disponibles (Efectivo, Tarjeta, Cheque, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.CharField(max_length=255)

    class Meta:
        db_table = 'METODO_PAGO'
        verbose_name = 'Método de Pago'
        verbose_name_plural = 'Métodos de Pago'

    def __str__(self):
        return self.descripcion


class PagoVenta(models.Model):
    """Pagos realizados en una venta"""
    idMetodoPago = models.ForeignKey(
        MetodoPago,
        on_delete=models.RESTRICT,
        db_column='idMetodoPago',
        primary_key=False
    )
    idVenta = models.ForeignKey(
        Venta,
        on_delete=models.RESTRICT,
        db_column='idVenta',
        primary_key=False
    )
    montoPagado = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='montoPagado'
    )
    fechaPago = models.DateTimeField(
        auto_now_add=True,
        db_column='fechaPago'
    )

    class Meta:
        db_table = 'PAGO_VENTA'
        verbose_name = 'Pago de Venta'
        verbose_name_plural = 'Pagos de Ventas'
        unique_together = ('idMetodoPago', 'idVenta')

    def __str__(self):
        return f"{self.idVenta} - {self.idMetodoPago}: {self.montoPagado}"


class TipoEntrega(models.Model):
    """Tipos de entrega (Para llevar, En sitio, Delivery, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.CharField(max_length=255)

    class Meta:
        db_table = 'TIPO_ENTREGA'
        verbose_name = 'Tipo de Entrega'
        verbose_name_plural = 'Tipos de Entrega'

    def __str__(self):
        return self.descripcion


class Categoria(models.Model):
    """Categorías de productos (Bebidas, Alimentos, Postres, etc)"""
    id = models.BigAutoField(primary_key=True)
    nombreCategoria = models.CharField(
        max_length=255,
        db_column='nombreCategoria'
    )
    estado = models.BooleanField(default=True)
    descripcion = models.TextField()

    class Meta:
        db_table = 'CATEGORIA'
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'

    def __str__(self):
        return self.nombreCategoria


class EstadoProducto(models.Model):
    """Estados de un producto (Activo, Descontinuado, etc)"""
    id = models.BigAutoField(primary_key=True)
    descripcion = models.CharField(max_length=255)

    class Meta:
        db_table = 'ESTADO_PRODUCTO'
        verbose_name = 'Estado de Producto'
        verbose_name_plural = 'Estados de Producto'

    def __str__(self):
        return self.descripcion


class Producto(models.Model):
    """Modelo de Producto a vender"""
    id = models.BigAutoField(primary_key=True)
    nombre = models.CharField(max_length=255)
    descripcion = models.TextField()
    costoUnitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='costoUnitario'
    )
    
    # Relaciones
    idCategoria = models.ForeignKey(
        Categoria,
        on_delete=models.RESTRICT,
        db_column='idCategoria'
    )
    idEstadoProducto = models.ForeignKey(
        EstadoProducto,
        on_delete=models.RESTRICT,
        db_column='idEstadoProducto'
    )

    class Meta:
        db_table = 'PRODUCTO'
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

    def __str__(self):
        return self.nombre


class DetalleVenta(models.Model):
    """Detalle de items en una venta"""
    id = models.BigAutoField(primary_key=True)
    cantidad = models.SmallIntegerField()
    precioUnitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='precioUnitario'
    )
    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    
    # Relaciones
    idVenta = models.ForeignKey(
        Venta,
        on_delete=models.RESTRICT,
        db_column='idVenta'
    )
    idProducto = models.ForeignKey(
        Producto,
        on_delete=models.RESTRICT,
        db_column='idProducto'
    )
    idTipoEntrega = models.ForeignKey(
        TipoEntrega,
        on_delete=models.RESTRICT,
        db_column='idTipoEntrega'
    )

    class Meta:
        db_table = 'DETALLE_VENTA'
        verbose_name = 'Detalle de Venta'
        verbose_name_plural = 'Detalles de Ventas'

    def __str__(self):
        return f"{self.idProducto.nombre} x {self.cantidad}"


class Factura(models.Model):
    """Modelo de Factura"""
    id = models.BigAutoField(primary_key=True)
    nit = models.CharField(max_length=50)
    razonSocial = models.CharField(max_length=255)
    nroFactura = models.CharField(
        max_length=50,
        db_column='nroFactura'
    )
    
    # Relaciones
    idVenta = models.OneToOneField(
        Venta,
        on_delete=models.RESTRICT,
        db_column='idVenta'
    )

    class Meta:
        db_table = 'FACTURA'
        verbose_name = 'Factura'
        verbose_name_plural = 'Facturas'

    def __str__(self):
        return f"Factura #{self.nroFactura}"


class Receta(models.Model):
    """Receta - Relación entre Productos e Insumos"""
    idProducto = models.ForeignKey(
        Producto,
        on_delete=models.RESTRICT,
        db_column='idProducto',
        primary_key=False
    )
    idInsumo = models.ForeignKey(
        Insumo,
        on_delete=models.RESTRICT,
        db_column='idInsumo',
        primary_key=False
    )
    cantidadNecesaria = models.IntegerField(
        db_column='cantidadNecesaria'
    )

    class Meta:
        db_table = 'RECETA'
        verbose_name = 'Receta'
        verbose_name_plural = 'Recetas'
        unique_together = ('idProducto', 'idInsumo')

    def __str__(self):
        return f"{self.idProducto.nombre} - {self.idInsumo.nombre}"
